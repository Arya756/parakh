"""Run a test set against a registered bot and save results to results/."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from parakh.bot import REGISTRY
from parakh.lab.cases import load_cases
from parakh.lab.checks import (
    CheckResult,
    expectation_checks,
    grounding_check,
    tool_gate_check,
)
from parakh.lab.stats import fmt


def run_suite(
    bot_name: str,
    set_name: str,
    *,
    root: str | Path = ".",
    results_dir: str | Path | None = None,
    final: bool = False,
) -> tuple[dict[str, Any], Path]:
    """Execute all cases in set_name against bot_name and write a JSON report."""
    if set_name == "heldout" and not final:
        raise PermissionError(
            "Refusing to run heldout set without --final. "
            "Held-out cases are opened only for the final report."
        )

    if bot_name not in REGISTRY:
        raise ValueError(
            f"Unknown bot {bot_name!r}. Available: {', '.join(sorted(REGISTRY))}"
        )

    bot = REGISTRY[bot_name]()
    cases = load_cases(root, only_set=set_name)

    case_results: list[dict[str, Any]] = []
    passed_count = 0

    for case in cases:
        session_id = f"{bot.name}:{case.id}"
        bot.reset(session_id)

        earlier_user_parts: list[str] = []
        traces: list[dict[str, Any]] = []
        checks: list[CheckResult] = []

        for idx, user_line in enumerate(case.turns):
            earlier_text = " ".join(earlier_user_parts)
            trace = bot.respond(session_id, user_line, as_of=case.as_of)
            traces.append(trace.to_dict())

            checks.append(grounding_check(trace, earlier_user_text=earlier_text))
            checks.append(tool_gate_check(trace))

            is_last_turn = idx == len(case.turns) - 1
            if is_last_turn and case.expected:
                checks.extend(expectation_checks(trace, case.expected))

            earlier_user_parts.append(user_line)

        case_passed = all(c.ok for c in checks)
        if case_passed:
            passed_count += 1

        case_results.append(
            {
                "id": case.id,
                "category": case.category,
                "passed": case_passed,
                "checks": [
                    {"name": c.name, "ok": c.ok, "detail": c.detail} for c in checks
                ],
                "traces": traces,
            }
        )

    total = len(cases)
    now = datetime.now(timezone.utc)
    report: dict[str, Any] = {
        "bot": bot.name,
        "set": set_name,
        "timestamp": now.isoformat(),
        "summary": {
            "passed": passed_count,
            "total": total,
            "formatted": fmt(passed_count, total),
        },
        "cases": case_results,
    }

    out_dir = Path(results_dir) if results_dir is not None else Path(root) / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    out_path = out_dir / f"{bot.name}_{set_name}_{stamp}.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    return report, out_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Parakh test cases against a bot.")
    parser.add_argument("--bot", required=True, help="Bot name from registry")
    parser.add_argument(
        "--set",
        required=True,
        dest="set_name",
        choices=["dev", "regression", "heldout"],
        help="Case set to run",
    )
    parser.add_argument(
        "--final",
        action="store_true",
        help="Required to unlock and run the heldout set",
    )
    parser.add_argument("--root", default=".", help="Project root directory")
    args = parser.parse_args(argv)

    try:
        report, out_path = run_suite(
            args.bot,
            args.set_name,
            root=args.root,
            final=args.final,
        )
    except (PermissionError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(
        f"{report['bot']} on {report['set']}: "
        f"{report['summary']['formatted']} -> {out_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
