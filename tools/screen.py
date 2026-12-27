#!/usr/bin/env python3
"""Deterministic first pass of submission screening: secrets and sensitive information.

    python screen.py ARA_DIR [--json]

Finds candidates only. A reviewer (the AI screening reviewer, then a person)
decides what each one is. Names, emails, usernames and affiliations are fine
and are not reported. The process and the rules are in SCREENING.md;
the reviewer's instructions are in tools/screener.md (in the public data repo).

Finding kinds:
  secret     a secret-like string or a secrets file           -> reject unless a false positive
  sensitive  a payment card, IBAN, US SSN or UK National Insurance
             number that passes its checksum/format rules, or a
             phone number or IP address                       -> judge each one
  review     something the scan could not check (too large, binary,
             symlink, hidden file)                            -> a person must look

Values are masked in the output so the report itself doesn't spread them;
`value_id` (a short hash) groups repeats of the same value.
Exit code 2 if any secret, 1 if any other finding, 0 if clean.

The secrets and the validated numbers (HIGH_CONFIDENCE, high_confidence_findings)
are also what the maintainer's pre-push check blocks in pushes to the public repo
(SCREENING.md, "What stays private").
"""
import bisect
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from safe_io import MAX_TEXT_BYTES, scan_tree  # noqa: E402

SECRETS = {
    "anthropic_key": r"sk-ant-[A-Za-z0-9_-]{20,}",
    "openai_key": r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}",
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{20,}",
    "aws_access_key": r"\bAKIA[0-9A-Z]{16}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}",
    "huggingface_token": r"\bhf_[A-Za-z0-9]{30,}",
    "google_api_key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "private_key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "credential_assignment": r"(?i)\b(?:api[_-]?key|secret|password|passwd|token|auth)\b[ \t]*[:=][ \t]*[\"'][^\"'\s]{12,200}[\"']",
    "url_with_credentials": r"https?://[^/\s:@]{1,256}:[^/\s@]{1,256}@",
}
# Number patterns start only where no digit comes before, so a long run of digits is tried
# once, not from every position; the quantifiers are bounded. They skip digits after a
# decimal point ("0.4111..."). Matches are then checked (VALIDATORS) to keep false
# positives low.
NOT_IN_NUMBER = r"(?<!\d)(?<!\d\.)"
SENSITIVE = {
    # Unbroken (a whole run of digits; letters may touch it, as in "cc4111..." from a dump,
    # see _in_hex_token), or grouped as printed on cards with one separator: 4-4-4-4, 4-6-5,
    # 4-6-4, not next to another 4-digit group. Commas, spaces and short numbers around it
    # (CSV rows, "4111... 123") don't stop a match.
    "card_number": NOT_IN_NUMBER + r"(?:\d{13,19}|(?<!\d{4}[ -])\d{4}([ -])(?:\d{4}\1\d{4}\1\d{4}|\d{6}\1\d{4,5})"
                   r"(?![ -]\d{4}))(?!\d|\.\d)",
    "iban": r"(?<![0-9A-Za-z_])[A-Z]{2}\d{2}(?:[A-Z0-9]{11,30}|(?: [A-Z0-9]{4}){2,7}(?: [A-Z0-9]{1,3})?)(?![0-9A-Za-z_])",
    "us_ssn": r"(?<![0-9A-Za-z_])(?<!\d\.)(?!000|666|9)\d{3}-(?!00)\d{2}-(?!0000)\d{4}(?![0-9A-Za-z_-]|\.\d)",
    "uk_ni_number": r"(?<![0-9A-Za-z_])[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z] ?\d{2} ?\d{2} ?\d{2} ?[A-D](?![0-9A-Za-z_])",
    # Lower confidence: for the screener to judge, not blocked by the public guard.
    "phone": r"(?<!\d)(?:\+\d{1,3}[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)",
    # Not part of a longer dotted number (version strings like 1.2.3.4.5).
    "ip_address": r"(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?!\.?\d)",
}
PATTERNS = [(kind, name, re.compile(pat)) for kind, table in (("secret", SECRETS), ("sensitive", SENSITIVE))
            for name, pat in table.items()]
SECRET_FILES = re.compile(r"^(?:\.env(?:\..*)?|\.ara_env|credentials\.json|\.netrc|\.pgpass|id_rsa|id_ed25519|.*\.pem|.*\.key)$")
# Media the ARA format expects. Their bytes aren't text, so the sensitive-data
# patterns only run over their text parts (metadata, PDF text); the secret
# patterns, which are long and specific, run over every byte.
MAGIC = {".png": (b"\x89PNG\r\n\x1a\n",), ".jpg": (b"\xff\xd8\xff",), ".jpeg": (b"\xff\xd8\xff",),
         ".gif": (b"GIF87a", b"GIF89a"), ".webp": (b"RIFF",), ".pdf": (b"%PDF-",)}


# ---------- validation of number matches ----------

def _luhn(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch) * (2 if i % 2 else 1)
        total += d - 9 if d > 9 else d
    return total % 10 == 0


def _card_issuer(d: str) -> bool:
    """A known issuer prefix (IIN) with a length that issuer uses."""
    n, p2, p3, p4 = len(d), int(d[:2]), int(d[:3]), int(d[:4])
    return ((d[0] == "4" and n in (13, 16, 19))                                  # Visa
            or ((51 <= p2 <= 55 or 2221 <= p4 <= 2720) and n == 16)               # Mastercard
            or (p2 in (34, 37) and n == 15)                                       # Amex
            or ((p4 == 6011 or 644 <= p3 <= 649 or p2 == 65) and 16 <= n <= 19)   # Discover
            or (3528 <= p4 <= 3589 and 16 <= n <= 19)                             # JCB
            or ((300 <= p3 <= 305 or p2 in (36, 38, 39)) and 14 <= n <= 19)       # Diners
            or (p2 == 62 and 16 <= n <= 19)                                       # UnionPay
            or ((p2 == 50 or 56 <= p2 <= 69) and 13 <= n <= 19))                  # Maestro


def _card_ok(val: str) -> bool:
    digits = re.sub(r"\D", "", val)
    return 13 <= len(digits) <= 19 and _card_issuer(digits) and _luhn(digits)


# Countries using IBAN and their IBAN length (SWIFT IBAN registry).
IBAN_LENGTHS = {
    "AD": 24, "AE": 23, "AL": 28, "AT": 20, "AZ": 28, "BA": 20, "BE": 16, "BG": 22, "BH": 22,
    "BR": 29, "BY": 28, "CH": 21, "CR": 22, "CY": 28, "CZ": 24, "DE": 22, "DK": 18, "DO": 28,
    "EE": 20, "EG": 29, "ES": 24, "FI": 18, "FO": 18, "FR": 27, "GB": 22, "GE": 22, "GI": 23,
    "GL": 18, "GR": 27, "GT": 28, "HR": 21, "HU": 28, "IE": 22, "IL": 23, "IQ": 23, "IS": 26,
    "IT": 27, "JO": 30, "KW": 30, "KZ": 20, "LB": 28, "LC": 32, "LI": 21, "LT": 20, "LU": 20,
    "LV": 21, "MC": 27, "MD": 24, "ME": 22, "MK": 19, "MR": 27, "MT": 31, "MU": 30, "NL": 18,
    "NO": 15, "PK": 24, "PL": 28, "PS": 29, "PT": 25, "QA": 29, "RO": 24, "RS": 22, "SA": 24,
    "SC": 31, "SE": 24, "SI": 19, "SK": 24, "SM": 27, "ST": 25, "SV": 28, "TL": 23, "TN": 24,
    "TR": 26, "UA": 29, "VA": 22, "VG": 24, "XK": 20,
}


def _iban_ok(val: str) -> bool:
    n = IBAN_LENGTHS.get(val[:2])
    if n is None:
        return False
    # Spaced form: the match may run on into a following word; stop at the country's length.
    s = ""
    for group in val.split(" "):
        if len(s) >= n:
            break
        s += group
    if len(s) != n:
        return False
    return int("".join(str(int(c, 36)) for c in s[4:] + s[:4])) % 97 == 1


def _ni_ok(val: str) -> bool:
    return val[:2] not in {"BG", "GB", "KN", "NK", "NT", "TN", "ZZ"} and val.count(" ") in (0, 4)


VALIDATORS = {"card_number": _card_ok, "iban": _iban_ok, "uk_ni_number": _ni_ok}
# What the public guard blocks: specific enough to need no judgement.
HIGH_CONFIDENCE = set(SECRETS) | {"card_number", "iban", "us_ssn", "uk_ni_number"}


def value_id(val: str) -> str:
    return hashlib.sha256(val.encode()).hexdigest()[:10]


def mask(kind: str, name: str, val: str) -> str:
    if kind == "secret":
        return val[:6] + f"…({len(val)} chars)"
    if name == "ip_address":
        return val.split(".")[0] + ".x.x.x"
    if name == "iban":
        return val[:2] + "…" + val[-2:]
    if name == "card_number":
        return "…" + re.sub(r"\D", "", val)[-4:]
    return "…" + val.replace(" ", "")[-2:]  # phone, SSN, NI number


# A CI clone URL whose password is only a variable reference ($NAME, ${NAME}, GitHub
# Actions ${{ ... }}) and whose user is a plain login (x-access-token, oauth2, ...) or
# another variable holds no secret. A token-like user name still counts.
VARIABLE_ONLY = re.compile(r"\$[A-Za-z_][A-Za-z0-9_]*|\$\{[A-Za-z_][A-Za-z0-9_]*\}|\$\{\{[^}]{1,200}\}\}")
PLAIN_LOGIN = re.compile(r"[A-Za-z0-9._-]{1,20}")
HEX = "0123456789abcdefABCDEF"


def _in_hex_token(text: str, start: int, end: int) -> bool:
    """Part of a hex run of 32+ characters (a hash or hex ID), not a card glued to letters."""
    left = text[max(0, start - 64):start]
    right = text[end:end + 64]
    run = (len(left) - len(left.rstrip(HEX))) + (end - start) + (len(right) - len(right.lstrip(HEX)))
    return run >= 32


def _ignored(name: str, m: re.Match) -> bool:
    val = m.group(0)
    if name == "ip_address":
        return val.startswith(("0.", "127.", "255."))
    if name == "url_with_credentials":
        user, _, password = val.split("://", 1)[1][:-1].partition(":")
        return (VARIABLE_ONLY.fullmatch(password) is not None
                and (PLAIN_LOGIN.fullmatch(user) or VARIABLE_ONLY.fullmatch(user)) is not None)
    if name == "card_number" and _in_hex_token(m.string, m.start(), m.end()):
        return True
    check = VALIDATORS.get(name)
    return check is not None and not check(val)


def scan_text(text: str, rel: str, kinds=("secret", "sensitive"), types=None):
    starts = None   # line starts, worked out at the first match
    out = []
    for kind, name, rx in PATTERNS:
        if kind not in kinds or (types is not None and name not in types):
            continue
        for m in rx.finditer(text):
            if _ignored(name, m):
                continue
            val = m.group(0)
            if starts is None:
                starts = [0] + [nl.end() for nl in re.finditer("\n", text)]
            lineno = bisect.bisect_right(starts, m.start())
            out.append({"kind": kind, "type": name, "file": rel, "line": lineno,
                        "match": mask(kind, name, val), "value_id": value_id(val)})
    return out


def high_confidence_findings(text: str, rel: str = ""):
    """Secrets and validated card/IBAN/SSN/NI numbers only (not phones or IPs)."""
    return scan_text(text, rel, types=HIGH_CONFIDENCE)


def png_text(raw: bytes, limit: int = 1 << 20) -> tuple[str, bool]:
    """Text chunks (tEXt, zTXt, iTXt) of a PNG, where authoring tools put metadata.

    Returns (text, complete). complete is False if a compressed chunk could not be read
    to its end: a broken stream, or more than `limit` bytes once decompressed.
    """
    import zlib

    def inflate(data):
        nonlocal complete
        d = zlib.decompressobj()
        try:
            text = d.decompress(data, limit)
        except zlib.error:
            complete = False
            return b""
        if not d.eof or d.unconsumed_tail:
            complete = False
        return text

    out, i, complete = [], 8, True
    while i + 8 <= len(raw):
        n = int.from_bytes(raw[i:i + 4], "big")
        kind, body = raw[i + 4:i + 8], raw[i + 8:i + 8 + n]
        if kind == b"tEXt":
            out.append(body.decode("latin-1"))
        elif kind == b"zTXt":
            key, _, rest = body.partition(b"\0")
            out.append(key.decode("latin-1") + " " + inflate(rest[1:]).decode("latin-1"))
        elif kind == b"iTXt":
            key, _, rest = body.partition(b"\0")
            flag, rest = rest[:1], rest[2:]
            _lang, _, rest = rest.partition(b"\0")
            _tkey, _, text = rest.partition(b"\0")
            if flag == b"\x01":
                text = inflate(text)
            out.append(key.decode("latin-1") + " " + text.decode("utf-8", "replace"))
        i += 12 + n   # keep going past IEND: chunks can be hidden after it
    return "\n".join(out), complete


def pdf_text(p: Path) -> str | None:
    try:
        import pymupdf
    except ImportError:
        return None
    try:
        with pymupdf.open(p) as doc:
            meta = " ".join(str(v) for v in (doc.metadata or {}).values() if v)
            return meta + "\n" + "\n".join(page.get_text() for page in doc)
    except Exception:  # noqa: BLE001 - a broken PDF is a review finding, not a crash
        return None


def no_line(findings):
    """Line numbers mean nothing inside extracted media text."""
    return [dict(f, line=0) for f in findings]


def scan_media(p: Path, rel: str, raw: bytes):
    ext = p.suffix.lower()
    out = []
    if not raw.startswith(MAGIC[ext]) or (ext == ".webp" and raw[8:12] != b"WEBP"):
        out.append({"kind": "review", "type": "not_what_it_claims", "file": rel, "line": 0,
                    "match": f"content is not a {ext} file; inspect by hand"})
        out.extend(scan_text(raw.decode("latin-1"), rel))
        return out
    out.extend(scan_text(raw.decode("latin-1"), rel, kinds=("secret",)))
    if ext == ".pdf":
        text = pdf_text(p)
        if text is None:
            out.append({"kind": "review", "type": "unscannable", "file": rel, "line": 0,
                        "match": "PDF text could not be extracted; check by hand"})
        else:
            out.extend(no_line(scan_text(text, rel, kinds=("sensitive",))))
    else:
        meta, complete = png_text(raw) if ext == ".png" else (raw[:65536].decode("latin-1"), True)
        if not complete:
            out.append({"kind": "review", "type": "unscannable", "file": rel, "line": 0,
                        "match": "PNG text chunk could not be fully read; check by hand"})
        out.extend(no_line(scan_text(meta, rel, kinds=("sensitive",))))
    return out


def scan(root: Path):
    root = Path(root)
    files, unsafe, hidden = scan_tree(root)
    findings = []
    for entry in unsafe:
        rel, _, why = entry.rpartition(": ")
        findings.append({"kind": "review", "type": "unsafe_entry", "file": rel, "line": 0, "match": why})
    paths = sorted(files + [root / h for h in hidden])
    for p in paths:
        rel = p.relative_to(root).as_posix()
        if SECRET_FILES.match(p.name):
            findings.append({"kind": "secret", "type": "secrets_file", "file": rel, "line": 0, "match": p.name})
        if rel in hidden:
            findings.append({"kind": "review", "type": "hidden_file", "file": rel, "line": 0,
                             "match": "hidden files are never published"})
        size = p.stat().st_size
        if size > MAX_TEXT_BYTES:
            findings.append({"kind": "review", "type": "unscannable", "file": rel, "line": 0,
                             "match": f"{size} bytes, larger than the {MAX_TEXT_BYTES} byte scan limit"})
            continue
        raw = p.read_bytes()
        if p.suffix.lower() in MAGIC:
            findings.extend(scan_media(p, rel, raw))
            continue
        if b"\0" in raw[:8192]:
            findings.append({"kind": "review", "type": "binary_file", "file": rel, "line": 0,
                             "match": "binary; scanned as text, check by hand"})
        findings.extend(scan_text(raw.decode("utf-8", errors="replace"), rel))
    findings.sort(key=lambda f: (f["file"], f["line"], f["kind"], f["type"]))
    return findings


def exit_code(findings) -> int:
    return 2 if any(f["kind"] == "secret" for f in findings) else (1 if findings else 0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: screen.py ARA_DIR [--json]")
    f = scan(Path(sys.argv[1]))
    if "--json" in sys.argv[2:]:
        print(json.dumps(f, indent=2))
    else:
        for x in f:
            print(f'{x["kind"]:9} {x["type"]:22} {x["file"]}:{x["line"]}  {x["match"]}')
        distinct = sorted({(x["type"], x["match"]) for x in f if x["kind"] == "sensitive"})
        print("\ndistinct sensitive values: " + "; ".join(f"{t}={m}" for t, m in distinct[:30]))
        counts = {k: sum(x["kind"] == k for x in f) for k in ("secret", "sensitive", "review")}
        print(f"{len(f)} finding(s): " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    sys.exit(exit_code(f))
