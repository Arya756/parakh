## Summary
We expand the voice dataset from 10 clips to 40–60 recorded Hinglish and English clips from 2 or 3 speakers (including background noise), plus 5–8 two-turn clips, and re-run the voice tests.

## Why this matters
Ten clips have confidence intervals too wide to measure real voice reliability. The PRD requires 40 to 60 clips across multiple speakers and noisy conditions, plus 5 to 8 two-turn clips to test spoken confirmation and context memory before the final report.

## What we are building
The full voice evaluation dataset in `data/voice/clips/`:
- Record 40 to 60 short Hinglish and English audio clips from 2 or 3 speakers, including some with background noise.
- Record 5 to 8 two-turn voice clips to test spoken tool confirmation and multi-turn context memory.
- Save the exact oracle transcript (and expected turn metadata) for every clip in `data/voice/clips/manifest.yaml`.
- Re-run the three-way voice test suite from #16 (typed, oracle transcript, real STT) and update the voice report in `results/`.

## Checklist
- [ ] Record 40 to 60 clips from 2 or 3 speakers, some with background noise
- [ ] Add 5 to 8 two-turn clips to test spoken confirmation and memory
- [ ] Save text for every clip in the manifest
- [ ] Re-run the voice tests and update the voice report

## Files and folders
- `data/voice/clips/` (40–60 single-turn clips + 5–8 two-turn clips + updated `manifest.yaml`)
- `results/` (updated voice report)

## Done when
`data/voice/clips/manifest.yaml` lists at least 40 single-turn clips from 2–3 speakers plus 5–8 two-turn clips, and the voice report runs cleanly on the full set with 95% confidence intervals.

## Not in this issue
- Building the STT/TTS adapters or script normalizer (handled in #15 and #16).

## Depends on and unlocks
Depends on: #16
Unlocks: #24

## PRD reference
Proposed Solution > Voice tests
