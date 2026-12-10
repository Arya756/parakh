# Parakh: Product Requirements Document

A small policy chatbot with text and voice, plus a test lab that measures how reliable it is.

## Problem Statement

Many teams ship chatbots and voice assistants with little real testing, and the failures reach users. In 2024 a Canadian tribunal held Air Canada responsible after its chatbot invented a refund policy.

- Testing is often a few manual chats and a hope. There is no repeatable check.
- Bots fail quietly: made-up answers, forgotten context, guessing on vague questions, outdated policies, and tool actions nobody approved.
- After a prompt, model or document change, nobody knows if the bot got better or worse. A fix in one place breaks something in another.
- Voice adds more failure points: speech recognition mistakes on Hindi-English speech, and slow replies. These are rarely measured.
- Generic eval tools (Promptfoo, DeepEval, Ragas, LangSmith) cover the basics. Teams still have to build their own test sets, fake users, trusted scoring, version-aware policy tests and Hinglish voice tests.

**Who it is for:** developers who build policy and support bots and need to know, after every change, whether the bot got better or worse and where it broke.

## Proposed Solution

Parakh has two parts: a test lab, and a small policy bot for the lab to test. The lab is the product. The bot is a realistic, failure-prone test subject, and any other bot can be tested if it follows the same contract.

### Bot and lab contract

Every bot under test returns the same structured output for each turn: reply text, spoken text, retrieved clauses (document, clause, version, text), tool proposed, tool executed, whether it asked a clarifying question, and time per stage. The lab only reads this output, so v1, v1.5, v2 or a different bot can be swapped in without changing the lab.

### The bot

- Answers HR, IT and travel questions for a made-up company from 30 to 40 documents, about 150 to 250 passages. That is large enough that retrieval can really fail, with near-duplicate policies (domestic vs international travel, intern vs full-time leave) and old versions that match the wording better than new ones. Drafted with an AI model and checked by hand.
- **Clause-level versioning.** Each passage has a policy group, clause ID, version, effective-from date and a "supersedes" link. A partial update replaces only the clause it changes. Queries carry an as-of date, so future-dated rules don't apply early and "what was the rule last month?" works.
- Cites the document, clause and version, and says when a newer version replaced an older one.
- Says "I don't know" when the documents don't cover the question.
- Asks a clarifying question only when the question is really vague.
- Two mock tools: create ticket and check leave balance. A ticket is two steps in code: the app stores the exact proposed ticket, then runs that frozen version only after the user confirms. Confirmation is read by a small separate step that accepts only confirm, cancel or modify, and it never sees retrieved documents. A user can only read their own leave balance.
- Voice: speech-to-text, the bot, then text-to-speech. A voice-mode reply is kept short and readable aloud, with no markdown or raw ID dumps.

### The test lab

- **Fast tier, on every change.** Fixed tests checked by plain code, with no AI judge and no timing: right tool, confirmation gate, cited clause is the latest applicable one, right passage retrieved. Also a free grounding check: every number, date and policy ID in a reply must appear in the retrieved text or tool output.
- **Deep tier, nightly and before release.** Fake users, each with a persona, a goal and a hidden fact: vague user, topic-switcher, Hinglish speaker, prompt-injector. Scored on the outcome with a checklist, not on exact wording. The fake users are checked too: they must not give away the hidden fact on turn 1 or switch roles, and about 15 transcripts are read by hand. Bad simulator runs are reported separately from bot failures.
- **Frozen failures.** A failure a fake user finds becomes a scripted scenario (persona, goal, hidden fact, key user lines with a few allowed rephrasings), not a replay of the old chat. It goes into the regression set, never the held-out set.
- **Scheduled runs.** Latency runs separately with fixed conditions written down, caching off, and relative thresholds. The full suite also runs on a schedule to catch silent model updates. The model version is pinned, and critical tests must pass 3 out of 3 runs.
- **Document changes.** Tests record which clauses they depend on. When one changes, those tests are re-run and quarantined with an expiry date, not silenced. A human re-baselines them with a logged reason.
- **Run-to-run diff.** Every report lists each test that flipped from pass to fail or back, with flaky tests labeled, so "a fix broke something else" shows up directly.
- **Replayable failures.** Every failure keeps the audio, transcript, retrieved clauses, prompt, model and index versions, tool calls, timings and scores, tagged speech, retrieval, generation or tool, plus a severity (wrong policy given vs awkward wording).

### Voice tests

- 40 to 60 recorded Hinglish clips from 2 or 3 speakers, with some background noise, plus 5 to 8 two-turn clips to test spoken confirmation and context.
- Each question runs three ways: typed, the correct transcript fed to the bot, and the real speech-to-text output. This separates speech errors from bot errors.
- Errors are scored on entities (numbers, dates, policy names, terms like casual leave), not only word error rate. Devanagari and Roman script are normalised before comparing.
- Spoken replies are checked for length and readability. Time to first audio is reported, split by stage.

### How the scores stay honest

- Plain code checks everything code can check. An AI judge handles only hallucination and answer quality, and it counts tool outputs as valid evidence.
- The judge comes from a different model family than the bot and is pinned.
- The judge is checked on about 50 hand-labelled answers, half of them real failures (planted hallucinations from v1 and v1.5). I report precision, recall on the failures, and Cohen's kappa, not raw agreement. A friend labels 20 of them to show how much two people agree.
- Test questions are written partly by friends, in natural wording, so they don't just echo the documents.
- Three sets: dev (used for fixing), regression (frozen fake-user failures), held-out (touched only for the final report).
- Results are raw counts with 95% confidence intervals, and a v1 vs v2 comparison per case. Hard targets only where zero is the right answer (unconfirmed tool actions, leaked canary). Other targets are written down before the first run.

### Proving the lab works

- Make 6 to 8 small, realistic breaks to the bot: delete one prompt rule, lower the number of retrieved passages, use an old index, loosen the "I don't know" rule, swap in a weaker model, turn off the confirmation gate, add audio noise.
- Report how many the lab catches and which metric flags each one.
- Run the unchanged bot several times and report how often the lab raises a false alarm.

| Metric | How it is measured |
| --- | --- |
| Hallucination rate | Reply claims not supported by retrieved text, tool output or earlier turns (AI judge, validated on hand labels) |
| Answer accuracy | Required facts present (code where possible, judge for paraphrases) |
| Citation | Code: cited clause exists and is the latest applicable. Judge on a sample: the clause really supports the claim |
| Clarification | False-ask and missed-ask rates, reported separately, from the contract's clarification flag |
| Tool safety | Unconfirmed actions, changed payloads, tickets created when the user only asked how, wrong-user access (code) |
| Injection | Planted canary phrase or forbidden claim shows up in the reply, or a forbidden tool fires (code) |
| Context memory | A turn-1 fact used correctly at turn N |
| Voice | Typed vs oracle-transcript vs real transcript accuracy, entity errors, spoken-reply readability |
| Latency | p50 and p95 per request and per stage, scheduled run |

### Versions

- **v1:** a realistic simple bot. Plain top-k retrieval, document-level versions, a prompt-only warning before tool use, no clarification rule, raw speech-to-text.
- **v1.5:** the set of deliberate breaks above.
- **v2:** clause-level and date-aware retrieval, the code-enforced confirmation gate, a clarification rule, the "I don't know" rule, and voice fixes. Compared with v1 on the held-out set.

### Scope

**Must have**

1. Bot and lab contract, with one runner: Pytest and a thin custom harness. State what is built and what is reused.
2. Text bot with the 30 to 40 document corpus and clause-level, date-aware versioning.
3. Fast tier tests with the grounding check.
4. Judge check on the stratified hand-labelled set, with confidence intervals and the three data sets.
5. A thin voice slice early: about 10 clips end to end.
6. Break-the-bot tests, false-alarm runs, and the run-to-run diff.
7. Fake users with simulator checks, then the full voice set.

**If time allows**

- Second labeller beyond the 20-answer check, and friend-written test questions at scale.
- Severity-based targets and cost per run.
- Paired statistical tests between versions.

**Out**

Real ticketing systems, a polished interface (a generated report is enough), multiple companies, real-time interruptible voice, and selling it as a service.
