#!/usr/bin/env python3
"""Build the static site for the-bod from a data repo.

Data repo layout (input):

    aras/<owner>/<repo>/...        the ARA's own files, untouched
    meta/<owner>/<repo>.json       commons metadata (title, licence, source, ...)

Hosted submissions use owner "hosted" and their slug as <repo>, matching the
URL contract of the submit-ara skill.

Site layout (output):

    index.html                     list of ARAs, with a filter box
    about.html                     licence, screening and removal policy
    index.json                     machine-readable index of every ARA
    llms.txt                       entry point for agents
    ara/<owner>/<repo>/index.html  one page per ARA
    ara/<owner>/<repo>/manifest.json
    raw/<owner>/<repo>/<path>      every file, byte for byte

Usage:

    python build_site.py --data <data repo> --out _site --base-url https://example.org/sub
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, urlparse

import markdown
import nh3
import yaml

SITE_NAME = "the-bod"
TAGLINE = "An open, neutral directory of Agent-Native Research Artifacts."
HERE = Path(__file__).resolve().parent

# Tags allowed in rendered Markdown. Anything else (script, iframe, style,
# event handlers) is stripped: ARA files are untrusted input.
ALLOWED_TAGS = {
    "a", "abbr", "b", "blockquote", "br", "code", "dd", "del", "details", "div",
    "dl", "dt", "em", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "i", "img", "kbd",
    "li", "ol", "p", "pre", "span", "strong", "sub", "summary", "sup", "table",
    "tbody", "td", "th", "thead", "tr", "ul",
}
ALLOWED_ATTRS = {
    "a": {"href", "title"},
    "img": {"src", "alt", "title"},
    "td": {"align"},
    "th": {"align"},
    "code": {"class"},
    "span": {"class"},
    "div": {"class"},
}

FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


# ---------------------------------------------------------------------------
# Reading the data repo
# ---------------------------------------------------------------------------

def read_frontmatter(paper: Path) -> tuple[dict, str]:
    """Return (frontmatter dict, body) for PAPER.md. Bad YAML gives {}."""
    if not paper.is_file():
        return {}, ""
    text = paper.read_text(encoding="utf-8", errors="replace")
    m = FRONTMATTER.match(text)
    if not m:
        return {}, text
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        data = {}
    return (data if isinstance(data, dict) else {}), text[m.end():]


def as_list(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return [str(v) for v in value]
    return [str(value)]


def list_files(root: Path) -> list[Path]:
    """Every file under root, sorted, skipping hidden files and folders."""
    out = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if p.is_file():
            out.append(p)
    return out


def load_entries(data: Path) -> list[dict]:
    """Collect one entry per ARA folder, merging meta/*.json over PAPER.md."""
    aras = data / "aras"
    entries = []
    if not aras.is_dir():
        return entries
    for owner_dir in sorted(p for p in aras.iterdir() if p.is_dir() and not p.name.startswith(".")):
        for ara_dir in sorted(p for p in owner_dir.iterdir() if p.is_dir() and not p.name.startswith(".")):
            owner, repo = owner_dir.name, ara_dir.name
            meta_path = data / "meta" / owner / f"{repo}.json"
            meta = {}
            if meta_path.is_file():
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            else:
                print(f"warning: no {meta_path.relative_to(data)}; using PAPER.md only", file=sys.stderr)
            fm, body = read_frontmatter(ara_dir / "PAPER.md")
            claims = as_list(fm.get("claims_summary"))
            trajectory = meta.get("trajectory", "trajectory.html")
            if trajectory and not (ara_dir / trajectory).is_file():
                trajectory = None
            entries.append({
                "owner": owner,
                "repo": repo,
                "dir": ara_dir,
                "title": meta.get("title") or fm.get("title") or repo,
                "authors": as_list(meta.get("authors") or fm.get("authors")),
                "domain": meta.get("domain") or fm.get("domain") or "",
                "year": meta.get("year") or fm.get("year") or "",
                "venue": meta.get("venue") or fm.get("venue") or "",
                "doi": meta.get("doi") or fm.get("doi") or "",
                "headline": meta.get("headline") or (claims[0] if claims else ""),
                "abstract": " ".join(str(meta.get("abstract") or fm.get("abstract") or "").split()),
                "claims_summary": claims,
                "license": meta.get("license", "unspecified"),
                "source": meta.get("source", {}),
                "submitted_at": meta.get("submitted_at", ""),
                "updated_at": meta.get("updated_at") or meta.get("submitted_at", ""),
                "revision": meta.get("revision", 1),
                "trajectory": trajectory,
                "paper_body": body,
                "files": list_files(ara_dir),
            })
    entries.sort(key=lambda e: (e["updated_at"], e["title"]), reverse=True)
    return entries


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------

def esc(s) -> str:
    return html.escape(str(s), quote=True)


def url_path(*parts: str) -> str:
    return "/".join(quote(p, safe="/-._~") for p in parts if p)


def render_markdown(text: str, raw_base: str) -> str:
    """Markdown -> sanitised HTML. Relative links point at the raw files."""
    rendered = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

    def rewrite(url: str) -> str:
        parsed = urlparse(url)
        if parsed.scheme or url.startswith(("#", "/", "//")):
            return url
        if url.startswith("./"):
            url = url[2:]
        return f"{raw_base}/{url}"

    def attr_filter(tag, attr, value):
        if (tag, attr) in {("a", "href"), ("img", "src")}:
            return rewrite(value)
        return value

    return nh3.clean(
        rendered,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRS,
        attribute_filter=attr_filter,
        url_schemes={"http", "https", "mailto"},
        link_rel="noopener nofollow ugc",
    )


def page(title: str, body: str, base: str, description: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description or TAGLINE)}">
<link rel="stylesheet" href="{base}/style.css">
<link rel="alternate" type="application/json" href="{base}/index.json" title="Index of all ARAs">
</head>
<body>
<header class="site">
  <a class="brand" href="{base}/">{SITE_NAME}</a>
  <nav><a href="{base}/">Artifacts</a><a href="{base}/about.html">About</a><a href="{base}/index.json">index.json</a><a href="{base}/llms.txt">llms.txt</a></nav>
</header>
<main>
{body}
</main>
<footer class="site">Content is under the licence shown on each artifact. Site code is MIT. <a href="{base}/about.html">How this works</a>.</footer>
</body>
</html>
"""


def clip(text: str, n: int = 200) -> str:
    """Shorten text to about n characters at a word boundary."""
    text = " ".join(str(text).split())
    if len(text) <= n:
        return text
    return text[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n} B"


# ---------------------------------------------------------------------------
# Site build
# ---------------------------------------------------------------------------

def build(data: Path, out: Path, base_url: str) -> dict:
    base_url = base_url.rstrip("/")
    base = urlparse(base_url).path.rstrip("/")  # path prefix for HTML links
    entries = load_entries(data)

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / ".nojekyll").write_text("")  # serve folders and files as they are
    shutil.copy(HERE / "style.css", out / "style.css")

    index_items = []
    for e in entries:
        o, r = e["owner"], e["repo"]
        page_rel = url_path("ara", o, r) + "/"
        raw_rel = url_path("raw", o, r)
        raw_dir = out / "raw" / o / r
        ara_out = out / "ara" / o / r
        ara_out.mkdir(parents=True)

        manifest_files = []
        for f in e["files"]:
            rel = f.relative_to(e["dir"]).as_posix()
            dest = raw_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dest)
            data_bytes = f.read_bytes()
            manifest_files.append({
                "path": rel,
                "size": len(data_bytes),
                "sha256": hashlib.sha256(data_bytes).hexdigest(),
                "raw": f"{base_url}/{raw_rel}/{url_path(rel)}",
            })

        manifest = {
            "id": f"{o}/{r}",
            "title": e["title"],
            "revision": e["revision"],
            "license": e["license"],
            "source": e["source"],
            "updated_at": e["updated_at"],
            "file_count": len(manifest_files),
            "total_bytes": sum(m["size"] for m in manifest_files),
            "files": manifest_files,
        }
        (ara_out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

        paths = {m["path"] for m in manifest_files}
        item = {
            "id": f"{o}/{r}",
            "title": e["title"],
            "authors": e["authors"],
            "domain": e["domain"],
            "year": e["year"],
            "venue": e["venue"],
            "doi": e["doi"],
            "headline": e["headline"],
            "abstract": e["abstract"],
            "license": e["license"],
            "revision": e["revision"],
            "submitted_at": e["submitted_at"],
            "updated_at": e["updated_at"],
            "page_url": f"{base_url}/{page_rel}",
            "manifest_url": f"{base_url}/{page_rel}manifest.json",
            "paper_url": f"{base_url}/{raw_rel}/PAPER.md" if "PAPER.md" in paths else None,
            "claims_url": f"{base_url}/{raw_rel}/logic/claims.md" if "logic/claims.md" in paths else None,
            "trajectory_url": f"{base_url}/{raw_rel}/{url_path(e['trajectory'])}" if e["trajectory"] else None,
        }
        index_items.append(item)
        (ara_out / "index.html").write_text(render_ara_page(e, item, manifest, base, raw_rel))

    generated = max((e["updated_at"] for e in entries if e["updated_at"]), default="")
    index = {
        "name": SITE_NAME,
        "description": TAGLINE,
        "updated_at": generated,
        "count": len(index_items),
        "aras": index_items,
    }
    (out / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False))
    (out / "llms.txt").write_text(render_llms_txt(index_items, base_url))
    (out / "index.html").write_text(render_index(index_items, base))
    (out / "about.html").write_text(render_about(base, base_url))
    return index


def render_ara_page(e: dict, item: dict, manifest: dict, base: str, raw_rel: str) -> str:
    raw_base = f"{base}/{raw_rel}"
    meta_bits = [b for b in (
        ", ".join(e["authors"]),
        " ".join(str(x) for x in (e["venue"], e["year"]) if x),
        e["domain"],
    ) if b]
    src = e["source"] or {}
    src_url = src.get("url")
    source_line = f'<a href="{esc(src_url)}" rel="noopener nofollow">{esc(src.get("type", "source"))}</a>' if src_url else esc(src.get("type", "hosted"))

    parts = [f"<h1>{esc(e['title'])}</h1>"]
    if meta_bits:
        parts.append(f"<p class=\"meta\">{' · '.join(esc(b) for b in meta_bits)}</p>")
    parts.append(
        "<p class=\"facts\">"
        f"<span>Licence: <strong>{esc(e['license'])}</strong></span>"
        f"<span>Revision {esc(e['revision'])}</span>"
        f"<span>Updated {esc(e['updated_at'] or 'unknown')}</span>"
        f"<span>Source: {source_line}</span>"
        "</p>"
    )
    links = [f'<a class="button" href="{base}/{url_path("ara", e["owner"], e["repo"])}/manifest.json">Manifest (JSON)</a>']
    if item["paper_url"]:
        links.append(f'<a class="button" href="{raw_base}/PAPER.md">PAPER.md</a>')
    if e["trajectory"]:
        links.insert(0, f'<a class="button primary" href="{raw_base}/{url_path(e["trajectory"])}">Open trajectory viewer</a>')
    parts.append(f"<p class=\"links\">{''.join(links)}</p>")
    if e["headline"]:
        parts.append(f"<p class=\"headline\">{esc(e['headline'])}</p>")

    if e["trajectory"]:
        # Sandboxed without allow-same-origin: the artifact's scripts run in an
        # opaque origin and cannot touch this site.
        parts.append(
            f'<iframe class="trajectory" sandbox="allow-scripts" loading="lazy" '
            f'src="{raw_base}/{url_path(e["trajectory"])}" title="Research trajectory"></iframe>'
        )

    if e["paper_body"].strip():
        parts.append(f'<section class="doc"><h2 class="label">PAPER.md</h2>{render_markdown(e["paper_body"], raw_base)}</section>')

    claims = e["dir"] / "logic" / "claims.md"
    if claims.is_file():
        parts.append(
            '<details class="doc"><summary>logic/claims.md</summary>'
            f'{render_markdown(claims.read_text(encoding="utf-8", errors="replace"), raw_base)}</details>'
        )

    rows = "".join(
        f'<tr><td><a href="{raw_base}/{url_path(m["path"])}">{esc(m["path"])}</a></td><td class="num">{human_size(m["size"])}</td></tr>'
        for m in manifest["files"]
    )
    parts.append(
        f'<details class="files"><summary>{manifest["file_count"]} files · {human_size(manifest["total_bytes"])}</summary>'
        f'<table><thead><tr><th>Path</th><th class="num">Size</th></tr></thead><tbody>{rows}</tbody></table></details>'
    )
    return page(f"{e['title']} · {SITE_NAME}", "\n".join(parts), base, e["headline"] or clip(e["abstract"]))


def render_index(items: list[dict], base: str) -> str:
    cards = []
    for it in items:
        search = " ".join([it["title"], " ".join(it["authors"]), it["domain"], it["headline"]]).lower()
        authors = ", ".join(it["authors"][:4]) + (" et al." if len(it["authors"]) > 4 else "")
        summary = it["headline"] or clip(it["abstract"], 220)
        cards.append(
            f'<li class="card" data-search="{esc(search)}">'
            f'<a class="title" href="{base}/{url_path("ara", *it["id"].split("/", 1))}/">{esc(it["title"])}</a>'
            f'<div class="meta">{esc(authors)}{" · " + esc(it["domain"]) if it["domain"] else ""}</div>'
            f'{"<p>" + esc(summary) + "</p>" if summary else ""}'
            f'<div class="tags"><span>{esc(it["license"])}</span>{"<span>trajectory</span>" if it["trajectory_url"] else ""}</div>'
            "</li>"
        )
    body = f"""<section class="intro">
<h1>{esc(TAGLINE)}</h1>
<p>Research packaged for agents: claims, code, evidence and the path that led there. Agents can start from <a href="{base}/llms.txt">llms.txt</a> or <a href="{base}/index.json">index.json</a>.</p>
</section>
<input id="filter" type="search" placeholder="Filter by title, author or domain" aria-label="Filter artifacts">
<p class="count"><span id="shown">{len(items)}</span> of {len(items)} artifacts</p>
<ul class="cards" id="cards">
{''.join(cards) or '<li class="empty">No artifacts yet.</li>'}
</ul>
<script>
const f=document.getElementById('filter'),cards=[...document.querySelectorAll('#cards .card')],shown=document.getElementById('shown');
f.addEventListener('input',()=>{{const q=f.value.toLowerCase().trim();let n=0;for(const c of cards){{const hit=!q||c.dataset.search.includes(q);c.hidden=!hit;n+=hit;}}shown.textContent=n;}});
</script>"""
    return page(SITE_NAME, body, base)


def render_llms_txt(items: list[dict], base_url: str) -> str:
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {TAGLINE} Each artifact (ARA) is a folder of plain files: PAPER.md (overview and index),",
        "> logic/claims.md (falsifiable claims), logic/ (problem, method, experiments), src/ (code),",
        "> trace/ (the exploration tree, including dead ends) and evidence/ (raw results).",
        "",
        "How to use this directory:",
        f"- Machine-readable index of every artifact: {base_url}/index.json",
        "- Each artifact has manifest.json listing every file with its raw URL and SHA-256.",
        "- Start with PAPER.md, then logic/claims.md; follow links into evidence/ and src/ as needed.",
        "- Check each artifact's licence before reuse and cite the original authors.",
        "",
        "## Artifacts",
        "",
    ]
    for it in items:
        target = it["paper_url"] or it["manifest_url"]
        desc = it["headline"] or clip(it["abstract"])
        lines.append(f"- [{it['title']}]({target}): {desc}".rstrip(": "))
    lines += ["", "## Optional", "", f"- [About and policies]({base_url}/about.html)", ""]
    return "\n".join(lines)


def render_about(base: str, base_url: str) -> str:
    body = f"""<h1>About {SITE_NAME}</h1>
<p>{esc(TAGLINE)} The goal is a single open place where agents can find existing research and build on it, so work is not repeated.</p>
<h2>How it works</h2>
<ul>
<li><strong>Storage:</strong> every artifact is a folder of files in a public GitHub repository. Anyone can fork it; this site is rebuilt from it on every change.</li>
<li><strong>Submission:</strong> through the <code>submit-ara</code> skill from the ARA toolchain, which uploads to this directory's API.</li>
<li><strong>Reading:</strong> people use these pages; agents use <a href="{base}/llms.txt">llms.txt</a>, <a href="{base}/index.json">index.json</a> and each artifact's <code>manifest.json</code>.</li>
</ul>
<h2>Licence</h2>
<p>New submissions must be under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Imported artifacts keep their original licence, shown on each page. Code inside an artifact's <code>src/</code> keeps its own licence.</p>
<h2>Screening</h2>
<p>Before anything is published, submissions are checked for secrets (API keys, tokens, passwords) and for personal data. Submissions with secrets are rejected; possible personal data is held for manual review. Nothing is made public until it passes.</p>
<h2>Removal</h2>
<p>Authors can withdraw an artifact with the update token they received on submission. To report personal data, a secret or another problem, open an issue in the data repository.</p>
"""
    return page(f"About · {SITE_NAME}", body, base)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=Path("."), help="data repo root (contains aras/ and meta/)")
    ap.add_argument("--out", type=Path, default=Path("_site"), help="output folder (replaced)")
    ap.add_argument("--base-url", default="http://localhost:8000", help="public URL the site is served at")
    args = ap.parse_args(argv)
    index = build(args.data.resolve(), args.out.resolve(), args.base_url)
    print(f"built {index['count']} artifact(s) into {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
