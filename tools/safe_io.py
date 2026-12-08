"""Safe reading of untrusted artifact folders.

Everything inside an ARA is attacker-controlled once uploads are open. Every
tool in commons reads artifact files through this module:

- symlinks, devices, FIFOs and anything outside the folder are never followed;
- hidden files are never published;
- file sizes are capped before reading;
- YAML is parsed without aliases (no billion-laughs, no cycles);
- tree_sha256() fingerprints the exact content a check looked at, so a
  report can't be reused after the files change.

    python safe_io.py hash ARA_DIR     # print the tree fingerprint
"""
from __future__ import annotations

import hashlib
import os
import stat
import sys
from pathlib import Path

import yaml

MAX_FILE_BYTES = 50 * 1024 * 1024   # largest single file we publish
MAX_TEXT_BYTES = 6 * 1024 * 1024    # largest file we parse as text
# Published under their own name only if the extension is known to be inert
# (browsers never run it as a document). Everything else, including HTML, SVG
# and any XML type, gets ".txt" appended so the host serves it as text/plain.
INERT_EXTENSIONS = {
    ".md", ".markdown", ".txt", ".json", ".yaml", ".yml", ".csv", ".tsv", ".log",
    ".py", ".ipynb", ".r", ".jl", ".sh", ".toml", ".cfg", ".ini", ".tex", ".bib",
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf",
}


def served_name(rel: str) -> str:
    """The path a file is published at: itself if inert, else with .txt appended."""
    return rel if Path(rel).suffix.lower() in INERT_EXTENSIONS else rel + ".txt"


def bad_name(name: str) -> str | None:
    """Why a file or folder name can't be published, or None."""
    try:
        name.encode("utf-8")
    except UnicodeEncodeError:
        return "name is not valid UTF-8"
    if any(ord(c) < 32 or ord(c) == 127 for c in name):
        return "control character in name"
    return None


def is_hidden(rel: Path) -> bool:
    return any(part.startswith(".") for part in rel.parts)


def scan_tree(root: Path) -> tuple[list[Path], list[str], list[str]]:
    """Walk root without following links.

    Returns (publishable files, unsafe entries, hidden entries), paths sorted.
    Unsafe: symlinks, non-regular files, files over MAX_FILE_BYTES.
    """
    root = Path(root)
    files, unsafe, hidden = [], [], []
    if not root.is_dir() or root.is_symlink():
        return files, [f"{root.name}: not a plain folder"], hidden
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        d = Path(dirpath)
        keep = []
        for name in sorted(dirnames):
            p = d / name
            rel = p.relative_to(root)
            why = "symlink" if p.is_symlink() else bad_name(name)
            if why:
                unsafe.append(f"{_show(rel)}: {why}")
            else:
                keep.append(name)
        dirnames[:] = keep
        for name in sorted(filenames):
            p = d / name
            rel = p.relative_to(root)
            if bad_name(name):
                unsafe.append(f"{_show(rel)}: {bad_name(name)}")
                continue
            try:
                st = p.lstat()
            except OSError:
                unsafe.append(f"{rel.as_posix()}: unreadable")
                continue
            if stat.S_ISLNK(st.st_mode):
                unsafe.append(f"{rel.as_posix()}: symlink")
            elif not stat.S_ISREG(st.st_mode):
                unsafe.append(f"{rel.as_posix()}: not a regular file")
            elif is_hidden(rel):
                hidden.append(rel.as_posix())
            elif st.st_size > MAX_FILE_BYTES:
                unsafe.append(f"{rel.as_posix()}: larger than {MAX_FILE_BYTES // (1024 * 1024)} MB")
            else:
                files.append(p)
    # Two files must never be published at the same URL (a.html is served as
    # a.html.txt, so an a.html.txt next to it would be overwritten).
    rels = {f.relative_to(root).as_posix() for f in files}
    clashes = {f for f in files if served_name(f.relative_to(root).as_posix()) != f.relative_to(root).as_posix()
               and served_name(f.relative_to(root).as_posix()) in rels}
    for f in sorted(clashes):
        rel = f.relative_to(root).as_posix()
        unsafe.append(f"{rel}: would be served at {served_name(rel)}, which is another file")
    files = [f for f in files if f not in clashes]
    return sorted(files), sorted(unsafe), sorted(hidden)


def _show(rel: Path) -> str:
    return rel.as_posix().encode("utf-8", "backslashreplace").decode("utf-8")


def safe_file(root: Path, rel: str | Path) -> Path | None:
    """root/rel if it is a regular, non-symlink file inside root, else None."""
    root = Path(root)
    p = root / rel
    try:
        if p.is_symlink() or not p.is_file():
            return None
        if not p.resolve().is_relative_to(root.resolve()):
            return None
        for parent in p.relative_to(root).parents:  # no symlinked folders on the way
            if (root / parent).is_symlink():
                return None
    except (OSError, ValueError):
        return None
    return p


def read_text(root: Path, rel: str | Path, limit: int = MAX_TEXT_BYTES) -> str:
    """Text of root/rel, or "" if missing, unsafe or too large."""
    p = safe_file(root, rel)
    if p is None or p.stat().st_size > limit:
        return ""
    return p.read_text(encoding="utf-8", errors="replace")


def safe_glob(root: Path, pattern: str) -> list[Path]:
    root = Path(root)
    return sorted(p for p in root.glob(pattern) if safe_file(root, p.relative_to(root)) is not None)


class NoAliasLoader(yaml.SafeLoader):
    """SafeLoader that refuses anchors/aliases (billion laughs, cycles)."""

    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise yaml.YAMLError("YAML aliases are not allowed in artifacts")
        return super().compose_node(parent, index)


def load_yaml(text: str):
    """Parse YAML safely; raises yaml.YAMLError (or RecursionError if absurdly nested)."""
    return yaml.load(text, Loader=NoAliasLoader)  # noqa: S506 - NoAliasLoader extends SafeLoader


def tree_sha256(root: Path) -> str:
    """Fingerprint of everything in root: every path, its type and its bytes.

    Includes hidden files and symlinks (by target), so any change at all
    changes the hash.
    """
    root = Path(root)
    h = hashlib.sha256(b"tree_sha256 v2\n")

    def field(b: bytes) -> bytes:  # length-prefixed, so fields can't run together
        return len(b).to_bytes(8, "big") + b

    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        d = Path(dirpath)
        for name in sorted(filenames) + sorted(n for n in dirnames if (d / n).is_symlink()):
            p = d / name
            rel = os.fsencode(p.relative_to(root))
            if p.is_symlink():
                kind, value = b"L", os.fsencode(os.readlink(p))
            elif p.is_file():
                fh = hashlib.sha256()
                with p.open("rb") as f:
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        fh.update(chunk)
                kind, value = b"F", fh.digest()
            else:
                kind, value = b"O", b""
            h.update(field(rel) + kind + field(value))
    return h.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "hash":
        print(tree_sha256(Path(sys.argv[2])))
    else:
        sys.exit("usage: safe_io.py hash ARA_DIR")
