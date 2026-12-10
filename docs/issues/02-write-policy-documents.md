## What and why
The bot needs documents to answer from, and they must be hard enough that retrieval can really fail. 10 to 15 short documents would fit in one prompt, so we need 30 to 40 with traps built in.

## Checklist
- [ ] Draft 30 to 40 policy documents for HR, IT and travel with an AI model, then edit them by hand
- [ ] Every document has front matter: policy_group, version, effective_from, supersedes
- [ ] Every clause has a clear clause_id
- [ ] Add near-duplicate pairs (domestic vs international travel, intern vs full-time leave)
- [ ] Add old versions whose wording matches common questions better than the new versions
- [ ] Add at least 3 partial updates that change only one clause of an older document
- [ ] Add at least 2 rules that start in the future
- [ ] Leave gaps: at least 8 realistic questions the documents cannot answer (list them in docs/unanswerable.md)
- [ ] Write scripts/validate_corpus.py that checks front matter, unique clause ids, and that every supersedes target exists

## Done when
the validator passes on all documents.

## Depends on
01
