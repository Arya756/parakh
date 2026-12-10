## Summary
We check that the base project's automated tests pass on GitHub and we pick the models and tools we will use for the bot, the AI judge, search, and voice. Writing these choices down now keeps later work moving without guesswork.

## Why this matters
The PRD requires pinned model versions (exact version numbers that do not silently change) and a judge model from a different model family than the bot so the judge does not favor its own style. Recording every tool choice in `docs/decisions.md` and storing API keys in `.env` (a local secrets file ignored by git) before building `v1` stops mid-project stalls and keeps scores honest.

## What we are building
No new code yet — this is a setup and decision check:
- Verify the existing `Fast Tier` workflow in `.github/workflows/fast-tier.yml` passes on `main` (it runs `pytest -q` on Python 3.11).
- Fill every `TBD` line in `docs/decisions.md`:
  - **To decide**: Bot model (exact pinned version)
  - **To decide**: Judge model (different model family than the bot, exact pinned version)
  - **To decide**: Vector store (database for storing text embeddings)
  - **To decide**: Speech-to-text tool (turns voice audio into text)
  - **To decide**: Text-to-speech tool (turns reply text into audio)
- Copy `.env.example` to `.env` and fill in `BOT_MODEL`, `BOT_API_KEY`, `JUDGE_MODEL`, `JUDGE_API_KEY`, `STT_PROVIDER`, and `TTS_PROVIDER`. Never commit `.env`.
- Paste the full PRD from `PARAKH_PRD.md` into `docs/PRD.md`.

## Checklist
- [ ] CI (fast-tier) is green on main
- [ ] Fill docs/decisions.md: bot model with an exact version
- [ ] Fill docs/decisions.md: judge model from a DIFFERENT model family than the bot, with an exact version
- [ ] Fill docs/decisions.md: vector store, speech-to-text tool, text-to-speech tool
- [ ] Copy .env.example to .env and add keys (never commit .env)
- [ ] Paste the PRD into docs/PRD.md

## Files and folders
- `docs/decisions.md` (updated)
- `docs/PRD.md` (updated)
- `.env` (created locally, ignored by `.gitignore`)

## Done when
`Fast Tier` CI is green on `main`. Every `TBD` line in `docs/decisions.md` is filled with pinned versions and chosen tools, and `docs/PRD.md` holds the full PRD. `.env` exists locally with working keys and does not appear in `git status`.

## Not in this issue
- Writing any policy documents or bot code (handled in #2, #3, #4).
- Adding new CI checks for pull requests (handled in #10).

## Depends on and unlocks
Depends on: none
Unlocks: #2

## PRD reference
Proposed Solution > How the scores stay honest; Proposed Solution > Scheduled runs
