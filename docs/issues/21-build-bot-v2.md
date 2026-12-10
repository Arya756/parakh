## What and why
v2 fixes the weaknesses the lab found in v1.

## Checklist
- [ ] Clause-level, date-aware retrieval that uses supersedes and as_of
- [ ] An "I don't know" rule when the documents do not cover the question
- [ ] A clarification rule: ask only when the question is really vague
- [ ] A code-enforced confirmation gate: the app stores the exact proposed ticket, a separate step reads only confirm, cancel or modify (and cannot see documents), and then runs the stored ticket
- [ ] A user can only read their own leave balance
- [ ] Voice replies keep the short readable format

## Done when
v2 does better than v1 on dev with no unexplained new failures.

## Depends on
07, 08, 19
