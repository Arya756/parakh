---
name: ponytail
description: Apply the PonyTail minimal-code discipline before writing or reviewing ANY code — a 7-rung ladder that avoids/reuses/deletes code, never cutting validation, security, data-loss, or accessibility. Use for all code generation, edits, and refactors.
category: software-development
---

# PonyTail — the lazy senior dev

> "He says nothing. He writes one line. It works."
> Adapted from DietrichGebert/ponytail (MIT). The goal is NOT fewest tokens — it is
> *write only what the task needs*, and the code ends up small because it is necessary,
> not golfed. Lower cost/latency is a side effect.

## The rung ladder — run AFTER understanding the problem, BEFORE writing code

Stop at the **first** rung that holds:

1. **Does this need to exist?** → No: skip it (YAGNI). Don't build the 120-line cache class.
2. **Already in this codebase?** → Reuse it; never rewrite what already works.
3. **Stdlib does it?** → Use the language's standard library (e.g. `pathlib`, `datetime`, `collections`).
4. **Native platform feature?** → Use it. `<input type="date">` not a date-picker component; CSS not a JS animation lib; `fetch` not a HTTP client dep.
5. **Installed dependency?** → Use it before adding a new one.
6. **One line?** → Write one line.
7. **Only then:** the minimum that works.

## The iron rules — NEVER cut
If a rung would delete one of these, stop at the rung *below* it:
- **Trust-boundary validation** (untrusted input, auth, permissions)
- **Data-loss handling** (destructive ops, migrations, deletes)
- **Security** (secrets, injection, CVE surface)
- **Accessibility** (semantic HTML, ARIA, keyboard nav)

PonyTail keeps every safety guard; a bare "write one-liners" prompt drops ~5%.

## Lazy about the solution, never about reading
- Read the code the change touches. Trace the real flow first.
- Reuse existing patterns/utils before inventing new ones.
- The ladder runs *after* comprehension, not instead of it.

## Worked example (from the upstream README)
Task: a date picker.
- **Without discipline:** install `flatpickr`, write a wrapper component, add a stylesheet, debate timezones → ~23–400 lines.
- **With PonyTail (rung 4 — native platform feature):**
  ```html
  <!-- ponytail: browser has one -->
  <input type="date">
  ```
One line. Accessible, localized, zero deps. Same for color picker (287→23 lines via `<input type="color">`).

## Intensity levels
- `off`  — normal behavior
- `lite` — apply ladder to *new* code only
- `full` (default) — ladder + flag over-engineering you notice in surrounding code
- `ultra` — full + proactively delete dead/redundant code you touch

## Review & audit reflexes (run on diffs / PRs / repos)
- **`/ponytail-review`** — review the current diff for over-engineering; hand back a *delete-list*.
- **`/ponytail-audit`** — audit the whole repo for over-engineering, not just the diff.
- **`/ponytail-debt`** — harvest `ponytail:` shortcuts you deferred into a ledger so "later" never becomes "never".
- **`/ponytail-gain`** — report measured impact (less code, less cost, more speed).
- **`/ponytail-help`** — quick reference for the above.

## Anti-patterns it kills
- Installing a library for what stdlib/native already does
- Wrapper components around native platform features
- Config/abstraction layers built before they have a caller
- "Future-proofing" code with no current caller
- Rewriting working code "cleaner"

## User response style (REQUIRED)
- Concise: lead with the answer or current status, not a preamble. No "Great question," "I'd be happy to," or restating the request.
- Step-by-step: every instruction names the file, the step, and the exact purpose. No step without a purpose.
- Plain-language: explain what a term means before using it. Define acronyms on first use.
- State time estimates upfront when a run will take >10 minutes.
- End with the next action + expected output, not a summary.

## Parakh project rules
- Tests, lab checks and validators are not "extra code". Never skip them to save lines.
- Never cut measurement guards: the held-out lock, pinned model versions, confidence intervals, and the confirmation gate in code.
- Reuse src/parakh/contract.py and the lab/ helpers before writing new ones.
- Prefer the standard library (json, pathlib, statistics). Ask before adding any package.
