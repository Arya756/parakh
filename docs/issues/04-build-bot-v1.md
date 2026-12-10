## What and why
This is the first working version of the bot. It is simple on purpose, so the lab has real weaknesses to find and v2 has something to improve.

## Checklist
- [ ] Bot follows the Bot interface in src/parakh/bot/base.py and is added to the REGISTRY as "v1"
- [ ] Retrieve the top-k clauses, ask the model to answer using only those clauses, and cite document, clause and version
- [ ] Keep chat history per session so multi-turn questions work
- [ ] Fill the whole TurnTrace: retrieved clauses, stage times (retrieval, llm), and versions (prompt, model, index, git commit)
- [ ] v1 has NO "I don't know" rule and NO clarification rule yet
- [ ] Try 10 questions by hand and save them in docs/v1-notes.md

## Done when
10 manual questions get answers with citations and a complete trace.

## Depends on
03
