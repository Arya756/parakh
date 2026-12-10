## Summary
We build the search index that splits the policy documents into clauses, turns them into embeddings (number lists that capture meaning), and returns the top matching clauses for a question.

## Why this matters
The PRD says the bot answers from 150 to 250 passages and every `TurnTrace` (`src/parakh/contract.py`) records retrieved clauses and the index version. For `v1`, search is plain top-k (the `k` closest matches) ignoring dates and `supersedes`, so `v1` can fall for old-version traps that `v2` fixes.

## What we are building
An indexing and search module in `src/parakh/corpus/` (will be created) using the vector store in `docs/decisions.md` (**To decide**: vector store):
- Load every `.md` file in `data/policies/` and split into clauses, keeping `doc_id`, `clause_id`, `version`, `effective_from`, and `text`.
- Create embeddings for each clause and store them in the chosen vector store.
- Compute `index_version` (a hash of the policy files) for `TurnTrace.versions["index"]`.
- Write `search(query, k, as_of=None) -> list[RetrievedClause]` using `RetrievedClause` from `src/parakh/contract.py`.
- In `v1`, `search` accepts `as_of` (the date treated as today) but ignores `as_of` and `supersedes`, returning the top `k` matches.

Add 3 tests in `tests/` (will be created): all clauses load, `search` returns `k` results, and `index_version` changes when a file changes.

## Checklist
- [ ] Load the documents and split them into clauses, keeping doc_id, clause_id, version, effective_from
- [ ] Create embeddings and store them in the chosen vector store
- [ ] Make an index_version value (a hash of the documents) so every result can say which index it used
- [ ] Write search(query, k, as_of) that returns a list of RetrievedClause
- [ ] For v1, search is plain top-k and ignores supersedes and as_of (v1 is meant to be simple)
- [ ] Add 3 tests: loads all clauses, returns k results, index_version changes when a document changes

## Files and folders
- `src/parakh/corpus/` (new index and search module, will be created)
- `tests/` (3 new index tests, will be created)

## Done when
Calling `search(query, k=5, as_of="2026-02-01")` on a sample policy question returns 5 `RetrievedClause` objects with full metadata (`doc_id`, `clause_id`, `version`, `effective_from`, `text`, `score`). `pytest -q` passes including all 3 new index tests.

## Not in this issue
- Date-aware filtering or `supersedes` resolution (handled in #21 for `v2`).
- Calling an LLM to write an answer (handled in #4).

## Depends on and unlocks
Depends on: #2
Unlocks: #4

## PRD reference
Proposed Solution > The bot; Proposed Solution > Versions (v1)
