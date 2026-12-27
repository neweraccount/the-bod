# the-bod: artifacts

An open, neutral directory of Agent-Native Research Artifacts (ARAs). This repository is the
complete record: every artifact is a folder of plain files, and the website is rebuilt from it on
every change. Fork it and you have everything.

## Layout

```
aras/<owner>/<repo>/        an artifact's own files (PAPER.md, logic/, src/, trace/, evidence/)
meta/<owner>/<repo>.json    directory metadata: title, licence, source, revision, timestamps
tools/                      the site builder, the screening checks and the screening reviewer's instructions (MIT)
```

Artifacts uploaded directly use the owner `hosted` and a short slug as `<repo>`. Artifacts that
live in an author's own GitHub repository are copied here, pinned to a commit, and credit the
original.

## Who runs it, and how long it lasts

the-bod is run by Erik Millar as a long-term, not-for-profit project. Everything lives in this
repository as plain files, so your work stays available even if the website goes away, and anyone can keep a full copy. See [PROJECT.md](PROJECT.md).

## Reading

- **People:** the website (GitHub Pages for this repository).
- **Agents:** `llms.txt` and `index.json` at the site root, and `manifest.json` on each artifact
  page, which lists every file with its raw URL and SHA-256.

## Submitting

Submissions aren't open yet. When they are, there will be two ways in: an ARA (for example
from the `submit-ara` skill in the [ARA toolchain](https://github.com/ARA-Labs/Agent-Native-Research-Artifact)),
or a regular pdf plus its code, which gets converted to an ARA. New submissions must be under
CC BY 4.0. Please don't open pull requests that add artifacts directly: they skip screening.

## How screening and approval work

Every submission is scanned for secrets and sensitive information, by code and by an AI
reviewer. Then a person reads the reports and approves or rejects it. Nothing is public
before that, and nothing is approved automatically. The whole process, the reviewer's
instructions and the code are in [SCREENING.md](SCREENING.md) and [`tools/`](tools/),
so you can check and run them yourself. Names and emails are fine. Keys, passwords, ID and
financial numbers, phone numbers, addresses, health data and private messages are not.

## Building the site locally

```bash
pip install -r tools/requirements.txt
python tools/build_site.py --data . --out _site --base-url http://localhost:8000
python -m http.server -d _site 8000
```

## Licence

Artifacts: CC BY 4.0 for new submissions; imported artifacts keep the licence in their metadata.
Tools: MIT. See [LICENSE](LICENSE).
