## Summary
We build a thin end-to-end voice pipeline (speech-to-text, bot, text-to-speech) and test it on about 10 recorded English and Hinglish audio clips.

## Why this matters
Voice adds extra failure points — speech recognition mistakes on Hindi-English speech, slow replies, and answers that sound terrible when read aloud (markdown bullets or raw policy IDs). The PRD says to build a thin 10-clip slice early so voice is not cut at the end.

## What we are building
Voice adapters in `src/parakh/voice/` (will be created) and a 10-clip starter set in `data/voice/clips/`:
- Record about 10 short audio clips (English and Hinglish) and save each clip's filename and exact oracle transcript in `data/voice/clips/manifest.yaml` (will be created).
- Build a speech-to-text (STT) adapter using the provider in `docs/decisions.md` (**To decide**: speech-to-text tool), saving the result in `TurnTrace.transcript`.
- Build a text-to-speech (TTS) adapter using the provider in `docs/decisions.md` (**To decide**: text-to-speech tool).
- Add a voice reply mode that writes a short, readable-aloud version of the answer (no markdown or raw ID dumps) into `TurnTrace.spoken_text`.
- Record all four stage times (`stt`, `retrieval`, `llm`, `tts`) in `TurnTrace.stage_latencies_ms`.

## Checklist
- [ ] Record about 10 short clips (English and Hinglish) and save the correct text in data/voice/clips/manifest.yaml
- [ ] Write the speech-to-text adapter
- [ ] Write the text-to-speech adapter
- [ ] Add a voice reply mode: short, no markdown, no long id lists, saved in spoken_text
- [ ] Save timings for stt, retrieval, llm and tts in the trace

## Files and folders
- `data/voice/clips/` (about 10 audio files + `manifest.yaml`, will be created)
- `src/parakh/voice/` (STT and TTS adapters, will be created)
- `tests/` (voice adapter tests, will be created)

## Done when
All 10 clips run end to end from audio input to audio output, producing a `TurnTrace` with `transcript`, `spoken_text` (no markdown/ID dumps), and non-zero `stt`, `retrieval`, `llm`, and `tts` timings.

## Not in this issue
- Scoring voice accuracy, entity errors, or Devanagari/Roman normalization (handled in #16).
- Recording the full 40 to 60 clip voice set (handled in #23).

## Depends on and unlocks
Depends on: #4
Unlocks: #16

## PRD reference
Proposed Solution > The bot; Proposed Solution > Scope (Must have #5)
