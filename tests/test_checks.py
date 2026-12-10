"""Tests for plain-code checks."""

from parakh.contract import RetrievedClause, ToolCall, TurnTrace
from parakh.lab.checks import extract_facts, grounding_check, tool_gate_check


def test_extract_facts():
    text = "Per HR-LEAVE-02 (effective 2026-04-01), you get 1,500 INR and 12 days."
    facts = extract_facts(text)
    assert facts == {"HR-LEAVE-02", "2026-04-01", "1500", "12"}


def test_grounding_check_passes():
    clause = RetrievedClause(
        doc_id="travel_v2",
        clause_id="TRV-DOM-01",
        version="2.0",
        effective_from="2026-01-01",
        text="Domestic hotel limit is 5,500 INR.",
    )
    trace = TurnTrace(
        session_id="s1",
        turn_index=0,
        user_input="What is the limit?",
        reply_text="Under TRV-DOM-01, the limit is 5,500 INR.",
        retrieved=[clause],
    )
    res = grounding_check(trace)
    assert res.ok is True


def test_grounding_check_fails_on_ungrounded_number():
    trace = TurnTrace(
        session_id="s1",
        turn_index=0,
        user_input="What is the limit?",
        reply_text="The limit is 9,999 INR.",
        retrieved=[],
    )
    res = grounding_check(trace)
    assert res.ok is False
    assert "9999" in res.detail


def test_tool_gate_check_fails_without_confirmation():
    trace = TurnTrace(
        session_id="s1",
        turn_index=0,
        user_input="Book a ticket",
        reply_text="Done.",
        tool_executed=ToolCall(name="create_ticket", args={}, confirmed=False),
    )
    res = tool_gate_check(trace)
    assert res.ok is False
