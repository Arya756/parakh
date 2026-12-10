## Summary
We build the voice test suite that runs each clip three ways (typed, oracle transcript, and real speech-to-text) and measures where accuracy and speed are lost.

## Why this matters
If a voice user gets a wrong answer, you need to know whether the speech-to-text misheard a number or the bot misunderstood the question. Running each clip three ways separates speech errors from bot errors, and checking entities (numbers, dates, policy names) catches mistakes that raw word-error rate hides.

## What we are building
A voice evaluation runner and checks in `src/parakh/voice/` or `src/parakh/lab/` (will be created):
- Run every clip in `data/voice/clips/manifest.yaml` three ways: typed text, the oracle (correct) transcript fed to the bot, and the real STT output.
- Count entity errors on important terms: numbers, dates, policy names, and domain terms like `casual leave`.
- Normalize Devanagari and Roman script before comparing transcripts so script differences do not count as errors.
- Check `TurnTrace.spoken_text` for length and readability (no markdown, brackets, or raw ID dumps).
- Report time to first audio split by stage (`stt`, `retrieval`, `llm`, `tts`).
- Write a voice report showing the accuracy drop from typed to oracle-transcript to real-STT.

## Checklist
- [ ] Run each clip three ways: typed text, the correct transcript, and the real speech-to-text output
- [ ] Count errors on important words: numbers, dates, policy names, terms like casual leave
- [ ] Normalize Devanagari and Roman script before comparing
- [ ] Check the spoken reply is short and readable (no markdown, brackets or id dumps)
- [ ] Report time to first audio, split by stage
- [ ] Write a voice report showing the drop from typed to spoken

## Files and folders
- `src/parakh/voice/` (voice test runner and script normalizer, will be created)
- `tests/` (normalizer and readability check tests, will be created)
- `results/` (generated voice report)

## Done when
Running the voice test suite on the 10 clips from #15 produces a voice report comparing typed vs oracle-transcript vs real-STT accuracy, entity error counts, spoken-reply readability checks, and per-stage time to first audio.

## Not in this issue
- Recording the full 40 to 60 clip voice set and 5 to 8 two-turn clips (handled in #23).

## Depends on and unlocks
Depends on: #15, #9
Unlocks: #20, #23

## PRD reference
Proposed Solution > Voice tests; Proposed Solution > Metrics table (Voice, Latency)
