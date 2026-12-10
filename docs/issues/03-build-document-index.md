## What and why
The bot needs to find the right clauses for a question. We store each clause with its metadata so we can later use versions and dates.

## Checklist
- [ ] Load the documents and split them into clauses, keeping doc_id, clause_id, version, effective_from
- [ ] Create embeddings and store them in the chosen vector store
- [ ] Make an index_version value (a hash of the documents) so every result can say which index it used
- [ ] Write search(query, k, as_of) that returns a list of RetrievedClause
- [ ] For v1, search is plain top-k and ignores supersedes and as_of (v1 is meant to be simple)
- [ ] Add 3 tests: loads all clauses, returns k results, index_version changes when a document changes

## Done when
searching a sample question returns clauses with full metadata.

## Depends on
02
