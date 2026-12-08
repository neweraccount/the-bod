# the-bod: artifacts

An open, neutral directory of Agent-Native Research Artifacts (ARAs). This repository is the
complete record: every artifact is a folder of plain files, and the website is rebuilt from it on
every change. Fork it and you have everything.

## Layout

```
aras/<owner>/<repo>/        an artifact's own files (PAPER.md, logic/, src/, trace/, evidence/)
meta/<owner>/<repo>.json    directory metadata: title, licence, source, revision, timestamps
tools/                      the site builder (MIT)
```

Artifacts uploaded directly use the owner `hosted` and a short slug as `<repo>`. Artifacts that
live in an author's own GitHub repository are copied here, pinned to a commit, and credit the
original.

## Reading

- **People:** the website (GitHub Pages for this repository).
- **Agents:** `llms.txt` and `index.json` at the site root, and `manifest.json` on each artifact
  page, which lists every file with its raw URL and SHA-256.

## Submitting

Use the `submit-ara` skill from the [ARA toolchain](https://github.com/ARA-Labs/Agent-Native-Research-Artifact).
New submissions must be under CC BY 4.0 and are screened for secrets and personal data before
anything is published. Please don't open pull requests that add artifacts directly; they skip
screening.

## Building the site locally

```bash
pip install -r tools/requirements.txt
python tools/build_site.py --data . --out _site --base-url http://localhost:8000
python -m http.server -d _site 8000
```

## Licence

Artifacts: CC BY 4.0 for new submissions; imported artifacts keep the licence in their metadata.
Tools: MIT. See [LICENSE](LICENSE).
