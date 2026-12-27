# the-bod: artifacts

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25685962.svg)](https://doi.org/10.5281/zenodo.25685962)
[![New work: CC BY 4.0](https://img.shields.io/badge/new%20work-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-lightgrey.svg)](LICENSE)

An open, neutral directory of Agent-Native Research Artifacts (ARAs). This repository is the
complete record: every artifact is a folder of plain files, and the website is rebuilt from it on
every change. Fork it and you have everything.

- **Built to last.** A long-term, not-for-profit project run by Erik Millar. A full snapshot
  is archived on [Zenodo](https://doi.org/10.5281/zenodo.25685962) every quarter, and copies
  are requested from Software Heritage and the Wayback Machine.
- **No one can lock it up.** Open licences that can't be taken back: anyone may copy, mirror
  or fork the whole directory, and carry on if the-bod ever stopped.
- **Copy it all in one command:** `git clone https://github.com/neweraccount/the-bod`

More in [PROJECT.md](PROJECT.md). How work is screened and approved: [SCREENING.md](SCREENING.md).

## Layout

```
aras/<owner>/<repo>/        an artifact's own files (PAPER.md, logic/, src/, trace/, evidence/)
meta/<owner>/<repo>.json    directory metadata: title, licence, source, revision, timestamps
tools/                      the site builder, the screening checks and the screening reviewer's instructions (MIT)
```

Artifacts uploaded directly use the owner `hosted` and a short slug as `<repo>`. Artifacts that
live in an author's own GitHub repository are copied here, pinned to a commit, and credit the
original.

## Reading

- **People:** the website, https://neweraccount.github.io/the-bod/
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
