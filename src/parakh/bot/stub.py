"""Stub bot used to test the lab itself."""

from __future__ import annotations

from parakh.contract import TurnTrace


class StubBot:
    """A minimal bot that always replies 'I don't know.'"""

    name = "stub"

    def __init__(self) -> None:
        self._turns: dict[str, int] = {}

    def reset(self, session_id: str) -> None:
        """Reset turn counter for this session."""
        self._turns[session_id] = 0

    def respond(
        self,
        session_id: str,
        user_input: str,
        *,
        as_of: str | None = None,
    ) -> TurnTrace:
        """Return a valid TurnTrace with a fixed 'I don't know.' reply."""
        turn_index = self._turns.get(session_id, 0)
        self._turns[session_id] = turn_index + 1
        return TurnTrace(
            session_id=session_id,
            turn_index=turn_index,
            user_input=user_input,
            reply_text="I don't know.",
            spoken_text="I don't know.",
            transcript="",
            retrieved=[],
            tool_proposed=None,
            tool_executed=None,
            tool_output="",
            clarification_asked=False,
            stage_latencies_ms={"stt": 0.0, "retrieval": 0.0, "llm": 0.0, "tts": 0.0},
            versions={"prompt": "stub", "model": "stub", "index": "stub", "git": "stub"},
        )
