## Summary
We lock in the test case YAML format, add a validator script that checks every case against the policy documents, and document how the three test sets work.

## Why this matters
The PRD separates test cases into three sets so scores stay honest: `dev` (used for fixing), `regression` (frozen fake-user failures), and `heldout` (touched only for the final report). Each case also records `depends_on` (the clause IDs it relies on) so when a policy clause changes, the lab knows which cases to re-run and quarantine.

## What we are building
`src/parakh/lab/cases.py` already defines `Case` and `load_cases(root, only_set=None)` and blocks `origin=fake_user` inside `data/cases/heldout/`. In this issue we add:
- `scripts/validate_cases.py` (will be created): runs `load_cases` across all sets, checks that every `depends_on` clause ID exists in `data/policies/`, and exits non-zero on any error.
- `docs/test-cases.md` (will be created): explains each field of `Case` (`id`, `set`, `category`, `turns`, `origin`, `persona`, `as_of`, `depends_on`, `expected`), how the three sets (`dev`, `regression`, `heldout`) are used, and 3 complete YAML examples.

Example case from `data/cases/dev/sample.yaml`:

```yaml
- id: dev-travel-hotel-01
  category: policy_qa
  origin: hand
  as_of: "2026-02-01"
  depends_on: [TRV-DOM-01]
  turns: ["What is the domestic hotel limit per night in a tier-1 city?"]
  expected: {must_include: ["5,500"], must_not_include: ["4,000"], must_cite: [TRV-DOM-01]}
```

## Checklist
- [ ] Write scripts/validate_cases.py that loads every case and reports problems
- [ ] Check that every depends_on clause id exists in the documents
- [ ] Keep the rule: heldout can never contain origin=fake_user
- [ ] Write docs/test-cases.md explaining the format, the three sets (dev, regression, heldout) and 3 example cases

## Files and folders
- `scripts/validate_cases.py` (will be created)
- `docs/test-cases.md` (will be created)

## Done when
Running `python scripts/validate_cases.py` exits with code 0 on all current cases and fails if given a missing `depends_on` clause ID or a `fake_user` case in `heldout/`. `docs/test-cases.md` documents the schema, all three sets, and 3 examples.

## Not in this issue
- Writing the 60 `dev` test cases (handled in #7).
- Writing the 40+ `heldout` test cases (handled in #14).

## Depends on and unlocks
Depends on: #2
Unlocks: #7, #8, #14

## PRD reference
Proposed Solution > The test lab (Document changes); Proposed Solution > How the scores stay honest
