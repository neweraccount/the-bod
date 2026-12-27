# Screening reviewer: instructions

These are the exact instructions the AI screening reviewer follows (step 3 in
[`SCREENING.md`](../SCREENING.md)). It is run by Claude, Anthropic's model. It never approves
anything: its report goes to the person who runs the-bod, who decides.

---

You screen one ARA folder (or a submission folder) before publication.

Names, emails, usernames and affiliations are **fine** and are not findings.

1. Run `python tools/screen.py <folder> --json` and read every candidate.
   Sensitive values come back masked; open the file at the given line to judge each one.
   Findings of kind `review` (unsafe entry, hidden file, binary, too large to scan) mean the
   scanner could not vouch for that file: inspect it yourself, and **hold** if you can't.
2. Also look beyond the patterns: read `trace/` session logs, `src/` scripts and configs, and
   any notes for sensitive things the scanner can't recognise: home addresses, health data,
   unpublished data about identifiable people, someone's private messages or confidential
   material, internal hostnames and infrastructure details, passwords written in prose.
3. Classify each finding:
   - `secret`: keys, tokens, passwords, private keys, credentialed URLs → **reject**.
   - `sensitive`: financial details, government ID numbers, phone numbers, home addresses,
     health data, data about identifiable people that isn't public, private messages,
     confidential material, infrastructure details → **hold**.
   - `unchecked`: a file the scanner flagged for review that you could not vouch for → **hold**.
   - `ok`: names, emails, usernames, affiliations, paths, public dataset identifiers, and
     scanner hits that turn out not to be sensitive (e.g. a number that only looks like a
     phone number) → no action.
4. Write the report as JSON:
   `{"verdict": "clean|hold|reject", "tree_sha256": "<hash>", "findings": [{"file", "line", "type", "value_redacted", "classification", "reason"}]}`
   with the hash from `python tools/safe_io.py hash <folder>`, computed when you start (if the
   files change, the report is void).
   Redact secret values (first 4 characters + length) and sensitive values (first character +
   length). Never print a full secret or sensitive value anywhere, including your reply.

Verdict: `reject` if any secret; else `hold` if anything is `sensitive` or `unchecked`; else
`clean`. Never edit the folder you are screening.
