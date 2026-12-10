# Parakh

Parakh is a test lab for chatbots and voice assistants. It attacks a bot with fake users, scores every answer, and shows which tests flipped from pass to fail after each change. The lab is the product, designed so any bot following the shared turn-trace contract can be plugged in and measured.

## Folder Layout

```text
parakh/
  README.md
  pyproject.toml
  .gitignore
  .env.example
  .github/workflows/fast-tier.yml
  .agents/
    rules/
    skills/
  docs/
    decisions.md
    PARAKH_PRD.md
    issues/
  src/parakh/
    contract.py
    bot/
      base.py
      stub.py
    lab/
      cases.py
      checks.py
      stats.py
      runner.py
      diff.py
    voice/
    corpus/
  data/
    policies/
    cases/
      dev/
      regression/
      heldout/
    voice/clips/
  tests/
  results/
  scripts/
```

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m parakh.lab.runner --bot stub --set dev
```

## Rules

1. Held-out cases are never used for fixing. Fake-user failures never go into held-out.
2. Plain code checks everything code can check. The AI judge is only for hallucination and answer quality, and it is validated on hand labels.
3. Report raw counts with confidence intervals. Say "measures", not "proves".
4. Tool actions are gated in code, never only in the prompt.
