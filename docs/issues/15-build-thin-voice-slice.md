## What and why
Voice is the easiest part to cut by mistake, so we build a small working version early.

## Checklist
- [ ] Record about 10 short clips (English and Hinglish) and save the correct text in data/voice/clips/manifest.yaml
- [ ] Write the speech-to-text adapter
- [ ] Write the text-to-speech adapter
- [ ] Add a voice reply mode: short, no markdown, no long id lists, saved in spoken_text
- [ ] Save timings for stt, retrieval, llm and tts in the trace

## Done when
all 10 clips go from audio in to audio out.

## Depends on
04
