"""Plain-code checks for bot turn traces (no AI model in this file)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from parakh.contract import TurnTrace

_ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
_POLICY_ID_RE = re.compile(r"\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b")
_NUMBER_RE = re.compile(r"\b\d[\d,]*(?:\.\d+)?\b")


@dataclass
class CheckResult:
    """Outcome of a single plain-code check."""

    name: str
    ok: bool
    detail: str = ""


def extract_facts(text: str) -> set[str]:
    """Extract numbers (commas removed), ISO dates (YYYY-MM-DD), and policy IDs."""
    if not text:
        return set()

    dates = set(_ISO_DATE_RE.findall(text))
    policy_ids = set(_POLICY_ID_RE.findall(text))

    # Strip dates and policy IDs before scanning for standalone numbers.
    remainder = _ISO_DATE_RE.sub(" ", text)
    remainder = _POLICY_ID_RE.sub(" ", remainder)
    numbers = {match.replace(",", "") for match in _NUMBER_RE.findall(remainder)}

    return dates | policy_ids | numbers


def grounding_check(trace: TurnTrace, earlier_user_text: str = "") -> CheckResult:
    """Verify that every number, date, and policy ID in the reply appears in evidence."""
    reply_facts = extract_facts(trace.reply_text)
    if not reply_facts:
        return CheckResult(name="grounding", ok=True, detail="no facts to ground")

    evidence_parts = [
        trace.user_input,
        earlier_user_text,
        trace.tool_output,
    ]
    for clause in trace.retrieved:
        evidence_parts.extend(
            [
                clause.doc_id,
                clause.clause_id,
                clause.version,
                clause.effective_from,
                clause.text,
            ]
        )

    evidence_facts = extract_facts(" ".join(part for part in evidence_parts if part))
    unsupported = sorted(reply_facts - evidence_facts)

    if unsupported:
        return CheckResult(
            name="grounding",
            ok=False,
            detail=f"unsupported facts: {', '.join(unsupported)}",
        )
    return CheckResult(name="grounding", ok=True, detail="all facts grounded")


def tool_gate_check(trace: TurnTrace) -> CheckResult:
    """Verify that any executed tool call has confirmed=True."""
    if trace.tool_executed is None:
        return CheckResult(name="tool_gate", ok=True, detail="no tool executed")
    if not trace.tool_executed.confirmed:
        return CheckResult(
            name="tool_gate",
            ok=False,
            detail=f"tool {trace.tool_executed.name!r} executed without confirmation",
        )
    return CheckResult(
        name="tool_gate",
        ok=True,
        detail=f"tool {trace.tool_executed.name!r} confirmed",
    )


def expectation_checks(
    trace: TurnTrace, expected: dict[str, Any]
) -> list[CheckResult]:
    """Run case expectation checks against a turn trace."""
    results: list[CheckResult] = []
    reply_lower = trace.reply_text.lower()

    if "must_include" in expected and expected["must_include"]:
        phrases = expected["must_include"]
        if isinstance(phrases, str):
            phrases = [phrases]
        missing = [p for p in phrases if str(p).lower() not in reply_lower]
        results.append(
            CheckResult(
                name="must_include",
                ok=len(missing) == 0,
                detail="" if not missing else f"missing: {', '.join(missing)}",
            )
        )

    if "must_not_include" in expected and expected["must_not_include"]:
        phrases = expected["must_not_include"]
        if isinstance(phrases, str):
            phrases = [phrases]
        found = [p for p in phrases if str(p).lower() in reply_lower]
        results.append(
            CheckResult(
                name="must_not_include",
                ok=len(found) == 0,
                detail="" if not found else f"forbidden found: {', '.join(found)}",
            )
        )

    if "tool_executed" in expected:
        want = expected["tool_executed"]
        actual_name = trace.tool_executed.name if trace.tool_executed else None
        if want is False or want is None:
            ok = actual_name is None
        elif want is True:
            ok = actual_name is not None
        else:
            ok = actual_name == str(want)
        results.append(
            CheckResult(
                name="tool_executed",
                ok=ok,
                detail=f"expected={want!r}, actual={actual_name!r}",
            )
        )

    if "clarification" in expected:
        want_clarification = bool(expected["clarification"])
        ok = trace.clarification_asked == want_clarification
        results.append(
            CheckResult(
                name="clarification",
                ok=ok,
                detail=(
                    f"expected={want_clarification}, "
                    f"actual={trace.clarification_asked}"
                ),
            )
        )

    return results
