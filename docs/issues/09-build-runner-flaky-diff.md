## What and why
We need one command that runs a set of cases, saves everything, and shows exactly which tests changed after a change.

## Checklist
- [ ] Runner saves results with versions: git commit, prompt, model, index
- [ ] Option to repeat each case N times (3 for critical cases); mark a case flaky if the results differ
- [ ] Summary prints raw counts with confidence intervals
- [ ] The diff command lists every case that broke or got fixed
- [ ] Write a readable markdown report into results/

## Done when
running v1 twice and diffing the files works.

## Depends on
07, 08
