## What and why
The base project is pushed. Before building, we make sure CI works and we choose the tools, so later work does not stop on these questions.

## Checklist
- [ ] CI (fast-tier) is green on main
- [ ] Fill docs/decisions.md: bot model with an exact version
- [ ] Fill docs/decisions.md: judge model from a DIFFERENT model family than the bot, with an exact version
- [ ] Fill docs/decisions.md: vector store, speech-to-text tool, text-to-speech tool
- [ ] Copy .env.example to .env and add keys (never commit .env)
- [ ] Paste the PRD into docs/PRD.md

## Done when
CI is green and every line in docs/decisions.md is filled.

## Depends on
none
