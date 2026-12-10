## What and why
Every test case must follow one clear format, with three separate sets, so the results can be trusted.

## Checklist
- [ ] Write scripts/validate_cases.py that loads every case and reports problems
- [ ] Check that every depends_on clause id exists in the documents
- [ ] Keep the rule: heldout can never contain origin=fake_user
- [ ] Write docs/test-cases.md explaining the format, the three sets (dev, regression, heldout) and 3 example cases

## Done when
the validate script passes and the doc is written.

## Depends on
02
