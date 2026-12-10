"""Compare two runner JSON reports and list cases that broke or got fixed."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def diff_runs(old_report: dict[str, Any], new_report: dict[str, Any]) -> dict[str, list[str]]:
    """Return case IDs that broke (pass -> fail) and got fixed (fail -> pass)."""
    old_status = {c["id"]: bool(c["passed"]) for c in old_report.get("cases", [])}
    new_status = {c["id"]: bool(c["passed"]) for c in new_report.get("cases", [])}

    broke: list[str] = []
    fixed: list[str] = []

    for case_id in sorted(set(old_status) & set(new_status)):
        was_ok = old_status[case_id]
        now_ok = new_status[case_id]
        if was_ok and not now_ok:
            broke.append(case_id)
        elif not was_ok and now_ok:
            fixed.append(case_id)

    return {"broke": broke, "fixed": fixed}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Diff two Parakh result JSON files.")
    parser.add_argument("old_json", help="Path to the older result JSON")
    parser.add_argument("new_json", help="Path to the newer result JSON")
    args = parser.parse_args(argv)

    old_report = json.loads(Path(args.old_json).read_text(encoding="utf-8"))
    new_report = json.loads(Path(args.new_json).read_text(encoding="utf-8"))

    result = diff_runs(old_report, new_report)
    broke = result["broke"]
    fixed = result["fixed"]

    print(f"Broke: {len(broke)}" + (f" ({', '.join(broke)})" if broke else ""))
    print(f"Fixed: {len(fixed)}" + (f" ({', '.join(fixed)})" if fixed else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
