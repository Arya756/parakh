## Summary
We test the AI judge against about 50 hand-labelled answers (half good, half real failures) and measure how well it agrees with human judgement before trusting its scores.

## Why this matters
The PRD points out a classic trap: if only 5% of answers are bad, a broken judge that always says "pass" looks 95% accurate. To test whether the judge actually catches failures, we build a balanced set where about half of the answers are real failures, measure precision, recall on failures, and Cohen's kappa (a score for agreement beyond chance), and have a friend label 20 of them to measure human-to-human agreement.

## What we are building
A hand-labelled calibration set and evaluation script:
- Collect about 50 answers: about 25 good answers and about 25 bad answers (taken from `v1`, deliberately broken runs, and a few planted hallucinations edited by hand).
- Label every answer by hand (`pass` or `fail` for hallucination and for answer accuracy).
- Have a friend independently label 20 of the 50 answers.
- Write `scripts/check_judge.py` (will be created) that runs the AI judge from #11 on the 50 answers and prints:
  - **Precision** (when the judge flags a failure, how often it is truly a failure)
  - **Recall on failures** (out of all real failures, how many the judge caught)
  - **Cohen's kappa** (agreement beyond chance) for judge vs you, and for you vs friend
- Save the numbers in `docs/judge-check.md` (will be created). If recall on failures is low, tune the judge prompt and re-run.

## Checklist
- [ ] Collect about 50 answers: about 25 good and about 25 bad (from bot v1, from deliberately broken runs, and a few hallucinations you plant by editing)
- [ ] Label each one by hand (pass or fail for hallucination and for accuracy)
- [ ] Ask a friend to label 20 of them
- [ ] Write a script that prints precision, recall on the failures, and Cohen's kappa (judge vs you, and you vs friend)
- [ ] Write the numbers in docs/judge-check.md
- [ ] If recall on failures is low, improve the judge prompt and check again

## Files and folders
- `data/judge_calibration/` (or equivalent labelled dataset, will be created)
- `scripts/check_judge.py` (will be created)
- `docs/judge-check.md` (will be created)

## Done when
About 50 answers are labelled (20 also labelled by a friend), `scripts/check_judge.py` runs and prints precision, failure recall, and both Cohen's kappa values, and `docs/judge-check.md` records the final numbers after any prompt tuning.

## Not in this issue
- Building the AI judge CLI itself (handled in #11).
- Running the judge on the `heldout` set (handled in #24).

## Depends on and unlocks
Depends on: #11
Unlocks: none

## PRD reference
Proposed Solution > How the scores stay honest
