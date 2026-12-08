#!/usr/bin/env python3
"""Mechanical subset of ARA Seal Level 1 (skills/compiler/references/validation-checklist.md).

Checks structure, required fields and cross-references. It does NOT check the
semantic items (are claims takeaways, do quotes match sources, is every
table/figure of the paper filed) - those need the source paper and a reviewer.

usage: l1check.py ARA_DIR [--json]
"""
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from safe_io import load_yaml, read_text, safe_file, safe_glob, scan_tree  # noqa: E402

MANDATORY_DIRS = ["logic", "logic/solution", "src", "trace", "evidence"]
MANDATORY_FILES = [
    "PAPER.md", "logic/problem.md", "logic/claims.md", "logic/concepts.md",
    "logic/experiments.md", "logic/solution/constraints.md", "logic/related_work.md",
    "src/environment.md", "trace/exploration_tree.yaml", "evidence/README.md",
]
NODE_TYPES = {"question", "decision", "experiment", "dead_end", "pivot"}
TYPE_FIELDS = {
    "question": ["description"], "experiment": ["result"],
    "dead_end": ["hypothesis", "failure_mode", "lesson"],
    "decision": ["choice", "alternatives"], "pivot": ["from", "to", "trigger"],
}


def blocks(text, prefix):
    """Split markdown into {ID: body} for headings like '## C01' or '### O1'."""
    out = {}
    for m in re.finditer(rf"^#{{2,3}}\s+({prefix}\d+)\b(.*?)(?=^#{{2,3}}\s|\Z)", text, re.M | re.S):
        out[m.group(1)] = m.group(2)
    return out


def ids_in(field, body):
    m = re.search(rf"\*\*{field}\*\*\s*:?\s*(.*)", body)
    return set(re.findall(r"\b([CE]\d+)\b", m.group(1))) if m else set()


def walk_nodes(node, acc):
    if isinstance(node, dict):
        if "id" in node or "type" in node:
            acc.append(node)
        for v in node.values():
            walk_nodes(v, acc)
    elif isinstance(node, list):
        for v in node:
            walk_nodes(v, acc)


def check(root: Path):
    R = []  # (status, check, detail)
    ok = lambda c, d="": R.append(("PASS", c, d))
    bad = lambda c, d="": R.append(("FAIL", c, d))
    warn = lambda c, d="": R.append(("WARN", c, d))
    read = lambda p: read_text(root, p)

    _, unsafe, hidden = scan_tree(root)
    (bad if unsafe or hidden else ok)("0 safe file tree", "; ".join(
        ([f"unsafe: {', '.join(unsafe[:5])}"] if unsafe else []) + ([f"hidden: {', '.join(hidden[:5])}"] if hidden else [])) or "no symlinks, special or hidden files")

    missing_dirs = [d for d in MANDATORY_DIRS if not (root / d).is_dir()]
    (bad if missing_dirs else ok)("1 mandatory dirs", ", ".join(missing_dirs) or "all present")
    missing = [f for f in MANDATORY_FILES if safe_file(root, f) is None or (root / f).stat().st_size <= 10]
    (bad if missing else ok)("2 mandatory files", ("missing/empty: " + ", ".join(missing)) if missing else "all 10 present")

    paper = read("PAPER.md")
    m = re.match(r"\A---\s*\n(.*?)\n---", paper, re.S)
    fm = {}
    try:
        fm = load_yaml(m.group(1)) if m else {}
    except (yaml.YAMLError, RecursionError) as e:
        bad("3 PAPER.md frontmatter", f"invalid YAML: {e}")
    if m and isinstance(fm, dict):
        lack = [k for k in ("title", "authors", "year") if k not in fm]
        (bad if lack else ok)("3 PAPER.md frontmatter", ("missing " + ", ".join(lack)) if lack else "title, authors, year")
    elif not m:
        bad("3 PAPER.md frontmatter", "no frontmatter")
    ("Layer Index" in paper and ok or bad)("3 PAPER.md Layer Index", "")

    claims_t = read("logic/claims.md")
    claims = blocks(claims_t, "C")
    if not claims:
        bad("4 claims.md blocks", "no ## C## blocks")
    else:
        need = ["Statement", "Conditions", "Sources", "Status", "Falsification criteria", "Proof", "Evidence basis"]
        gaps = {cid: [f for f in need if f"**{f}**" not in body] for cid, body in claims.items()}
        gaps = {k: v for k, v in gaps.items() if v}
        (bad if gaps else ok)(f"4 claims.md fields ({len(claims)} claims)",
                              "; ".join(f"{k}: no {', '.join(v)}" for k, v in gaps.items()) or "all fields present")

    prob = read("logic/problem.md")
    lack = [x for x, pat in (("O#", r"^###\s+O\d+"), ("G#", r"^###\s+G\d+"), ("Key Insight", r"## Key Insight|\*\*Insight\*\*")) if not re.search(pat, prob, re.M)]
    (bad if lack else ok)("4 problem.md", ("missing " + ", ".join(lack)) if lack else "observations, gaps, key insight")

    exp_t = read("logic/experiments.md")
    exps = blocks(exp_t, "E")
    if len(exps) < 3:
        (bad if not exps else warn)("4 experiments.md count", f"{len(exps)} blocks (target >=3)")
    need = ["Verifies", "Evidence", "Run", "Setup", "Procedure"]
    gaps = {}
    for eid, body in exps.items():
        lack = [f for f in need if f"**{f}**" not in body]
        if not re.search(r"\*\*Expected (outcome|results)\*\*", body):
            lack.append("Expected outcome")
        if lack:
            gaps[eid] = lack
    if exps:
        (bad if gaps else ok)(f"4 experiments.md fields ({len(exps)} experiments)",
                              "; ".join(f"{k}: no {', '.join(v)}" for k, v in gaps.items()) or "all fields present")

    heur = read("logic/solution/heuristics.md")
    if heur:
        hs = blocks(heur, "H")
        gaps = {h: [f for f in ("Rationale", "Sensitivity", "Bounds") if f"**{f}**" not in b] for h, b in hs.items()}
        gaps = {k: v for k, v in gaps.items() if v}
        (bad if gaps or not hs else ok)(f"4 heuristics.md ({len(hs)})", "; ".join(f"{k}: no {', '.join(v)}" for k, v in gaps.items()) or "ok")

    rw = read("logic/related_work.md")
    rws = blocks(rw, "RW")
    lack = [f for f in ("Type", "Delta") if f"**{f}**" not in rw]
    (bad if not rws or lack else ok)(f"4 related_work.md ({len(rws)} entries)", ("missing " + ", ".join(lack)) if lack else ("no RW blocks" if not rws else "ok"))

    con = read("logic/concepts.md")
    n_con = len(re.findall(r"^## ", con, re.M))
    (bad if "**Definition**" not in con else (warn if n_con < 5 else ok))(f"4 concepts.md ({n_con} sections)", "")

    # Evidence
    ev = root / "evidence"
    ev_md = safe_glob(root, "evidence/tables/*.md") + safe_glob(root, "evidence/figures/*.md")
    ev_text = {p: read(p.relative_to(root)) for p in ev_md}
    no_src = [p.name for p in ev_md if "**Source**" not in ev_text[p]]
    no_png = [p.name for p in ev_md if safe_file(root, p.with_suffix(".png").relative_to(root)) is None]
    (bad if no_src else ok)(f"6 evidence Source field ({len(ev_md)} files)", ", ".join(no_src))
    (bad if no_png else ok)("6 evidence screenshots (.png)", f"{len(no_png)}/{len(ev_md)} missing" if no_png else "all present")
    figs = safe_glob(root, "evidence/figures/*.md")
    fig_gaps = [p.name for p in figs if not all(f"**{f}**" in ev_text.get(p, "") for f in ("Figure type", "Extraction method", "Reading confidence"))]
    if figs:
        (bad if fig_gaps else ok)("6 figure metadata", ", ".join(fig_gaps) or "Figure type / Extraction method / Reading confidence")
    readme = read("evidence/README.md")
    (ok if re.search(r"^\|.*\|.*\|", readme, re.M) else bad)("7 evidence/README.md index table", "")

    # Tree
    tree_t = read("trace/exploration_tree.yaml")
    try:
        tree = load_yaml(tree_t) if tree_t else None
    except (yaml.YAMLError, RecursionError) as e:
        tree = None
        bad("8 exploration_tree.yaml parses", str(e).splitlines()[0])
    if isinstance(tree, dict):
        ok("8 exploration_tree.yaml parses", "")
        ("tree" in tree and ok or bad)("8 top-level 'tree' key", "")
        nodes = []
        try:
            walk_nodes(tree.get("tree", tree), nodes)
        except RecursionError:
            nodes = []
            bad("8 tree nesting", "exploration tree nested too deeply")
        nodes = [n for n in nodes if isinstance(n, dict)]
        ids = {n["id"] for n in nodes if isinstance(n.get("id"), str) and n["id"]}
        problems = []
        for n in nodes:
            t = n.get("type")
            if not isinstance(n.get("id"), str) or not isinstance(t, str) or t not in NODE_TYPES:
                problems.append(f"{str(n.get('id'))[:40]}: bad id or type {str(t)[:40]!r}")
                continue
            if n.get("support_level") not in ("explicit", "inferred"):
                problems.append(f"{n['id']}: no support_level")
            for f in TYPE_FIELDS[t]:
                if f not in n:
                    problems.append(f"{n['id']}: no {f}")
            deps = n.get("also_depends_on") or []
            if not isinstance(deps, list):
                deps = [deps]
            for dep in deps:
                if not isinstance(dep, str) or dep not in ids:
                    problems.append(f"{n['id']}: also_depends_on {dep} unresolved")
            for c in re.findall(r"\b(C\d+)\b", str(n.get("evidence", ""))):
                if c not in claims:
                    problems.append(f"{n['id']}: evidence {c} not in claims.md")
        (bad if problems else ok)(f"8 tree nodes ({len(nodes)})", "; ".join(problems[:8]) + (" …" if len(problems) > 8 else ""))

    # Cross-layer
    probs = []
    for cid, body in claims.items():
        for e in ids_in("Proof", body):
            if e.startswith("E") and e not in exps:
                probs.append(f"{cid} Proof→{e}")
        for c in ids_in("Dependencies", body):
            if c.startswith("C") and c not in claims:
                probs.append(f"{cid} Dependencies→{c}")
    for eid, body in exps.items():
        for c in ids_in("Verifies", body):
            if c.startswith("C") and c not in claims:
                probs.append(f"{eid} Verifies→{c}")
        m = re.search(r"\*\*Evidence\*\*\s*:?\s*(.*)", body)
        for p in re.findall(r"(evidence/[\w./-]+\.\w+)", m.group(1) if m else ""):
            if safe_file(root, p) is None:
                probs.append(f"{eid} Evidence→{p}")
    if heur and (root / "src/execution").is_dir():
        for p in re.findall(r"\*\*Code ref\*\*\s*:?\s*.*?(src/[\w./-]+)", heur):
            if safe_file(root, p.rstrip(".,)")) is None:
                probs.append(f"Code ref→{p}")
    (bad if probs else ok)("9 cross-layer references", "; ".join(probs[:10]) or "all resolve")

    for p in safe_glob(root, "src/execution/*.py"):
        if "# Grounding:" not in read(p.relative_to(root)):
            bad("5 code grounding tag", p.name)
    return R


def summary(results) -> dict:
    """Counts plus the failing and warning checks, for metadata and the site."""
    out = {k.lower(): sum(1 for r in results if r[0] == k) for k in ("PASS", "WARN", "FAIL")}
    out["issues"] = [{"status": s, "check": c, "detail": d} for s, c, d in results if s != "PASS"]
    out["passed"] = out["fail"] == 0
    return out


if __name__ == "__main__":
    root = Path(sys.argv[1])
    res = check(root)
    if "--json" in sys.argv[2:]:
        print(json.dumps(summary(res), indent=2))
        sys.exit(0 if summary(res)["passed"] else 1)
    for s, c, d in res:
        print(f"{s:4}  {c}{'  — ' + d if d else ''}")
    n = summary(res)
    print(f"\n{root.name}: {n['pass']} pass, {n['warn']} warn, {n['fail']} fail")
    sys.exit(0 if n["passed"] else 1)
