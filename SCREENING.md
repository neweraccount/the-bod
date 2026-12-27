# How work gets onto the-bod

The short version: every submission is checked by code and by an AI reviewer, both
published here in full. Then **a person reads the reports and decides**. Nothing is public
until they say yes. Everything that decides what gets published is in this repository, so
you can read it, run it and fork it.

## Status (last updated 2026-12-27)

Submissions aren't open yet. Everything on the site now was compiled by the-bod from openly
licensed (CC BY) papers. Each one was screened, checked against its sources, and approved by
the person who runs the-bod before it was published. Those first works were screened before
`meta/` started recording screening, so their records don't show it. Steps that aren't
built yet say so below.

## The steps

1. **Received, not public** *(not built yet: submissions aren't open)*. A submission will be
    either an ARA (Agent-Native Research Artifact) or a pdf plus its code. It is kept
    privately until a decision is made.

2. **Automatic checks** (code in [`tools/`](tools/), MIT licence):

    - structure: required files and fields, cross-references ([`tools/l1check.py`](tools/l1check.py));
    - size limits (50 MB a file) and safe paths: no links, nothing outside the folder. Files
      a browser could run (like HTML) are served as plain text ([`tools/safe_io.py`](tools/safe_io.py));
    - secrets and sensitive information ([`tools/screen.py`](tools/screen.py)): pattern
      matching, with checksums (e.g. the Luhn check for card numbers) to cut false alarms.
      It also reads the text inside PDFs (with pymupdf installed; without it, the PDF is
      flagged for a person) and text stored inside PNG images. It doesn't open zip files or
      other archives.

3. **Screening review (AI).** An AI reviewer (Claude, Anthropic's model) reads the scanner's
    results and the files themselves, to catch what patterns can't: a home address written in
    prose, health data, someone's private messages. Its exact instructions are
    [`tools/screener.md`](tools/screener.md). It never approves anything.

4. **Triage (AI)** *(not built yet)*. A small, cheap model will write a short report: is this
    coherent, is it written up as research, is it at least a little useful to someone? The
    exact prompt and model will be published in `tools/` before it is used.

5. **A person decides.** The reports go to the person who runs the-bod. They approve or
    reject each work themselves. **Nothing is approved automatically.** If that ever changes,
    this page will change first. *(The private inbox for submissions isn't built yet. For
    now, the person reads each work's reports themselves before it is published.)* Once
    submissions open, a rejection will say why, kindly.

6. **Conversion (pdf + code only).** An approved pdf and codebase is converted to an ARA by
    the open [ARA compiler](https://github.com/ARA-Labs/Agent-Native-Research-Artifact), so
    everything is in one format. The original pdf and code stay viewable next to it. The
    converted ARA is screened again (steps 2 and 3), and the person checks it before it goes
    up.

7. **Published, with honest labels** (below). For new work, the checks it passed, and when,
    are recorded in its `meta/<owner>/<repo>.json`.

Screening results are tied to the exact files they checked by a fingerprint of the whole
folder (`tree_sha256`, from `python tools/safe_io.py hash <folder>`). If any file changes
afterwards, the result no longer counts and the work is screened again.

## What screening looks for

**Fine, and published as they are:** names, emails, usernames, affiliations, file paths,
public dataset identifiers. People should be able to see who did the work.

**Rejected:** secrets, such as API keys, tokens, passwords, private keys, links with
credentials in them, and `.env`-style files.

**Held for the person to decide:**

- financial details (card numbers, bank and tax numbers);
- government ID numbers;
- phone numbers and home addresses;
- health data;
- data about identifiable people that isn't already public;
- anyone's private messages, and confidential material;
- internal hostnames and infrastructure details.

A held work isn't published as it is. Once submissions open, the submitter will be told
what was found (never the value itself), so they can remove it and send it again. Some
things look sensitive but aren't, like a number in a data table that only looks like a phone
number. The reviewer notes those, and they don't stop anything.

**Files the scanner couldn't check** (hidden files, links, binary files, files too large to
scan): the reviewer opens them, and if it can't vouch for one, the work is held. Hidden
files are never published.

**The rule:** any secret means reject. Otherwise, anything sensitive, or anything the
reviewer couldn't check, means hold. Otherwise the work is clean, and it goes to the person
for approval.

Reports never show a full value. The reviewer's report cuts secrets to their first 4
characters plus a length, and sensitive details to their first character plus a length. The
scanner masks values in its output too.

## Labels

Each work shows what it has been through:

- **screened, not verified.** It passed the structure check, the compiler's own checks and
  screening, and the person approved it. Nobody has checked that its results are right.
- **verified** (tagged "meets standard" on the site). The structure and compiler checks,
  screening, plus an independent
  review of its rigour and a spot-check of at least 10 randomly chosen numbers against the
  original sources. The page says who or what did the spot-check.

Checks that weren't done show as "not done", never as passed.

## What stays private, and why

- **The reports, and the decisions on them.** They point at the very details screening
  exists to keep private. Once submissions open, the person who sent a work will get the
  reasons for any decision on it.
- **One extra check on the maintainer's own pushes** to this repository. It compares
  everything against a short list of the project's own private terms, so that list isn't
  published (publishing it would publish them).

Everything else that decides what gets published is here: the scanner, the rules above, the
reviewer's instructions, the triage prompt (once it exists) and the site builder.

## Check it yourself

```bash
pip install -r tools/requirements.txt pymupdf   # pymupdf lets the scanner read PDFs
python tools/screen.py path/to/folder           # add --json for machine-readable output
python tools/l1check.py path/to/ara
python tools/safe_io.py hash path/to/folder     # the fingerprint reports are tied to
```

`screen.py` exits with 2 if it finds a secret, 1 for anything else worth a look, and 0 if
clean. It finds candidates. A reviewer decides what each one is.

## Getting something removed

If something here shouldn't be public, open an issue on this repository saying which work
and file. **Don't paste the sensitive detail itself** into the issue. It will be taken down,
and because git keeps old versions, the history will be rewritten so it's really gone. A
contact email for removal requests is coming.

## In the future: checks by other agents *(not built yet)*

Today one AI reviewer screens each work, alongside the automatic checks. Later, works may also be screened and checked by
other agents:

- **newer models**, re-checking published work as new models come out, so mistakes in older
  work can be caught and fixed, relabelled or taken down;
- **other people's agents**, so checks don't only come from the-bod or from a work's own
  authors.

Each check would say which agent or model did it, what it checked and when, and its
instructions would be published here like the reviewer's. Their reports go to the same
person, who still decides. The rules for this will be on this page before any of it is used.

## Changes to this process

This page and `tools/` change only through commits to this repository, so the history shows
what changed and when.
