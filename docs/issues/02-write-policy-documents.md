## Summary
We write the made-up company's policy documents that the bot answers from. This is the knowledge base of the whole project, so it must be big and tricky enough that finding the right answer can really go wrong.

## Why this matters
The PRD says the bot works from 30 to 40 documents (about 150 to 250 passages). With only 10 to 15 short documents, the whole set fits into one prompt, so the bot would never need to search and the lab would have nothing to catch. Real company policies also change over time, so the documents must include old versions, small updates, and rules that start in the future. The PRD calls this clause-level versioning (tracking each rule section by its own ID, version, and start date).

## What we are building
A folder `data/policies/` with 30 to 40 markdown files for a fictional company, covering HR, IT, and travel. Each file starts with YAML front matter (metadata at the top of the file):
- `policy_group` (for example `travel-domestic`)
- `version` (for example `"2.0"`)
- `effective_from` (an ISO date, for example `"2026-04-01"`)
- `supersedes` (which older clause or document version this replaces, or `null`)

Every clause inside a file has its own `clause_id` (for example `TRV-DOM-01`), because later issues cite and test at clause level. Example header:

```yaml
---
policy_group: travel
version: "2.0"
effective_from: "2026-01-01"
supersedes: "1.0"
---
```

The documents must include traps on purpose:
- Near-duplicate pairs, like domestic vs international travel, or intern vs full-time leave
- Old versions whose wording matches common questions better than the newer version
- At least 3 partial updates that change only one clause of an older document
- At least 2 rules that start in the future
- Gaps: at least 8 realistic questions that no document answers (listed in `docs/unanswerable.md`, will be created)

We draft the documents with an AI model, then check and edit them by hand. A small script, `scripts/validate_corpus.py` (will be created), checks the front matter, that `clause_id` values are unique within a version, and that every `supersedes` target exists.

## Checklist
- [ ] Draft 30 to 40 policy documents for HR, IT and travel with an AI model, then edit them by hand
- [ ] Every document has front matter: policy_group, version, effective_from, supersedes
- [ ] Every clause has a clear clause_id
- [ ] Add near-duplicate pairs (domestic vs international travel, intern vs full-time leave)
- [ ] Add old versions whose wording matches common questions better than the newer versions
- [ ] Add at least 3 partial updates that change only one clause of an older document
- [ ] Add at least 2 rules that start in the future
- [ ] Leave gaps: at least 8 realistic questions the documents cannot answer (list them in docs/unanswerable.md)
- [ ] Write scripts/validate_corpus.py that checks front matter, unique clause ids, and that every supersedes target exists

## Files and folders
- `data/policies/*.md` (30 to 40 policy files)
- `docs/unanswerable.md` (will be created)
- `scripts/validate_corpus.py` (will be created)

## Done when
`data/policies/` holds 30 to 40 hand-checked documents totaling roughly 150 to 250 clauses, including all required traps. `docs/unanswerable.md` lists at least 8 gap questions. Running `python scripts/validate_corpus.py` exits with code 0 and reports no errors.

## Not in this issue
- Splitting clauses into embeddings or building search (handled in #3).
- Writing test cases in `data/cases/` (handled in #6 and #7).

## Depends on and unlocks
Depends on: #1
Unlocks: #3, #6

## PRD reference
Proposed Solution > The bot
