"""Tests for the bot/lab TurnTrace contract."""

from parakh.contract import RetrievedClause, ToolCall, TurnTrace


def test_turn_trace_to_dict():
    clause = RetrievedClause(
        doc_id="travel_policy_v2",
        clause_id="TRV-DOM-01",
        version="2.0",
        effective_from="2026-01-01",
        text="Cap is 5,500 INR.",
        score=0.92,
    )
    tool = ToolCall(name="create_ticket", args={"topic": "travel"}, confirmed=True)
    trace = TurnTrace(
        session_id="s1",
        turn_index=0,
        user_input="What is the hotel cap?",
        reply_text="It is 5,500 INR.",
        retrieved=[clause],
        tool_proposed=tool,
        tool_executed=tool,
        tool_output="ticket-123",
    )

    data = trace.to_dict()
    assert data["session_id"] == "s1"
    assert data["reply_text"] == "It is 5,500 INR."
    assert data["retrieved"][0]["clause_id"] == "TRV-DOM-01"
    assert data["tool_executed"]["confirmed"] is True
