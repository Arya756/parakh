## What and why
A judge can be wrong. If it says "fine" every time, it would look 95% right when only 5% of answers are bad. So we test it on a set where half the answers are real failures.

## Checklist
- [ ] Collect about 50 answers: about 25 good and about 25 bad (from bot v1, from deliberately broken runs, and a few hallucinations you plant by editing)
- [ ] Label each one by hand (pass or fail for hallucination and for accuracy)
- [ ] Ask a friend to label 20 of them
- [ ] Write a script that prints precision, recall on the failures, and Cohen's kappa (judge vs you, and you vs friend)
- [ ] Write the numbers in docs/judge-check.md
- [ ] If recall on failures is low, improve the judge prompt and check again

## Done when
docs/judge-check.md has the numbers and the judge catches most real failures.

## Depends on
11
