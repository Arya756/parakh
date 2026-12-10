## Summary
We build `v1` of the text policy bot. It searches the index for relevant clauses, asks the chosen language model to answer with citations, and returns a complete `TurnTrace`.

## Why this matters
The PRD says the lab only reads the bot's `TurnTrace` (defined in `src/parakh/contract.py`), so any bot version can be swapped in without changing the lab. `v1` is built simple on purpose: it has no "I don't know" rule and no clarification rule. Those missing guardrails give the lab real failures to catch before we build `v2`.

## What we are building
A bot class in `src/parakh/bot/` (will be created) registered in `src/parakh/bot/__init__.py` as `REGISTRY["v1"]`, implementing the `Bot` protocol from `src/parakh/bot/base.py` (`name`, `reset(session_id)`, `respond(session_id, user_input, *, as_of=None) -> TurnTrace`):
- Call `search(user_input, k, as_of=as_of)` from `src/parakh/corpus/` (created in #3).
- Keep per-session chat history (cleared by `reset(session_id)`) so multi-turn questions work.
- Ask the pinned bot model from `docs/decisions.md` (**To decide**: bot model) to answer using only the retrieved clauses and cite `doc_id`, `clause_id`, and `version`.
- Do NOT add an "I don't know" rule or a clarification rule yet.
- Fill `TurnTrace` completely: `retrieved`, `stage_latencies_ms` (`retrieval` and `llm`), and `versions` (`prompt`, `model`, `index`, `git`).
- Run 10 manual questions against `v1` and save the questions, answers, and observations in `docs/v1-notes.md` (will be created).

## Checklist
- [ ] Bot follows the Bot interface in src/parakh/bot/base.py and is added to the REGISTRY as "v1"
- [ ] Retrieve the top-k clauses, ask the model to answer using only those clauses, and cite document, clause and version
- [ ] Keep chat history per session so multi-turn questions work
- [ ] Fill the whole TurnTrace: retrieved clauses, stage times (retrieval, llm), and versions (prompt, model, index, git commit)
- [ ] v1 has NO "I don't know" rule and NO clarification rule yet
- [ ] Try 10 questions by hand and save them in docs/v1-notes.md

## Files and folders
- `src/parakh/bot/` (`v1` bot module, will be created; `src/parakh/bot/__init__.py` updated)
- `docs/v1-notes.md` (will be created)

## Done when
`REGISTRY["v1"]` is registered and works with `python -m parakh.lab.runner --bot v1 --set dev`. All 10 manual questions in `docs/v1-notes.md` have cited answers and complete `TurnTrace` fields (including non-zero latencies and all four version strings).

## Not in this issue
- Mock tools (`create_ticket`, `check_leave_balance`) (handled in #5).
- Voice input/output (`stt`, `tts`, `spoken_text`) (handled in #15).
- "I don't know" and clarification rules (handled in #21).

## Depends on and unlocks
Depends on: #3
Unlocks: #5, #8, #15

## PRD reference
Proposed Solution > Bot and lab contract; Proposed Solution > The bot; Proposed Solution > Versions (v1)
