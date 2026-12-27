# Who runs the-bod, and why your work is safe here

the-bod is a long-term project, built to last for as long as research needs a place to keep
it. It is free, open source and not for profit, and it will stay that way. It is maintained
by Erik Millar.

## Your work won't be lost

Your work doesn't depend on one server staying up:

- **Everything is plain files in a public git repository**, with its full history. The
  website is only a view of that repository. If the website went down tomorrow, every work
  would still be there, byte for byte.
- **Archived every quarter, outside GitHub.** A full snapshot goes to
  [Zenodo](https://doi.org/10.5281/zenodo.25685962), the open research archive run by CERN,
  with a persistent DOI: 10.5281/zenodo.25685962 always points to the newest snapshot. Each
  quarter the website is also saved to the Internet Archive's
  [Wayback Machine](https://web.archive.org/web/*/neweraccount.github.io/the-bod/*), and
  Software Heritage, the long-term archive for source code, is asked to keep a copy of the
  repository (requested; not yet confirmed).
- **Reading needs no server of ours.** The site is static pages rebuilt from the repository.
  Once submissions open, only sending new work will need a running server. If that server is
  down, nothing already published is affected.
- **Copies can be checked.** Every work has a `manifest.json` listing each file with its
  SHA-256 fingerprint, so any copy can be checked against the original.

## No one can lock it up

- **Open licences that can't be taken back.** New work is CC BY 4.0 (imported work keeps its
  own open licence, shown on its page) and the code is MIT. Both are irrevocable: once a work
  is published here, anyone may copy, mirror and build on it, forever, on the terms of its
  licence (for CC BY, that means crediting the authors). That includes copies made without asking anyone.
- **Authors keep their copyright.** the-bod doesn't own your work. It only hosts it under the
  open licence (CC BY 4.0 for new work, or the original licence for imported work).
- **The rules are public.** How work is screened and approved, and the code that does it, is
  public ([SCREENING.md](https://github.com/neweraccount/the-bod/blob/main/SCREENING.md)).
  The reports stay private to protect the people who submit; SCREENING.md says why. The
  maintainer decides only what gets added, and takes things down only when they shouldn't be
  public (see "Getting something removed" there).
- **If the-bod ever stopped, anyone could carry on.** Every fork is the complete directory:
  the works, their metadata, the site builder and the screening tools.

## Copy everything yourself

One command gets the whole directory, with its full history:

```bash
git clone https://github.com/neweraccount/the-bod
```

Or download any quarterly snapshot from [Zenodo](https://doi.org/10.5281/zenodo.25685962).
To run your own copy of the website:

```bash
cd the-bod
pip install -r tools/requirements.txt
python tools/build_site.py --data . --out _site --base-url http://localhost:8000
python -m http.server -d _site 8000
```

Planned *(not done yet)*: a second live mirror outside GitHub, a home for the repository
under a neutral organisation rather than a personal account, and a written plan for who keeps
the-bod running if the maintainer can't.

## Not for profit

Reading and submitting are free, with no account needed to read, no ads, no tracking and no
paywall. Your work is never sold. Running costs (hosting, and the AI that screens
submissions) are kept low by design. If the-bod takes on support to cover them, from
research institutions or grants, it will stay free, open source and not for profit.

If your institution or organisation would like to help keep the-bod running, please [open an
issue](https://github.com/neweraccount/the-bod/issues) on the-bod's repository.
