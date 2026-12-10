"""Shared contract between the Parakh test lab and any bot under test."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class RetrievedClause:
    """A single policy clause returned by retrieval."""

    doc_id: str
    clause_id: str
    version: str
    effective_from: str  # ISO date string (YYYY-MM-DD)
    text: str
    score: float = 0.0


@dataclass
class ToolCall:
    """A tool call proposed or executed during a turn."""

    name: str
    args: dict[str, Any] = field(default_factory=dict)
    # confirmed is set by app code, never by the model
    confirmed: bool = False


@dataclass
class TurnTrace:
    """Structured output returned by a bot for one conversation turn."""

    session_id: str
    turn_index: int
    user_input: str
    reply_text: str
    spoken_text: str = ""
    transcript: str = ""  # speech-to-text output
    retrieved: list[RetrievedClause] = field(default_factory=list)
    tool_proposed: ToolCall | None = None
    tool_executed: ToolCall | None = None
    tool_output: str = ""
    clarification_asked: bool = False
    stage_latencies_ms: dict[str, float] = field(
        default_factory=lambda: {"stt": 0.0, "retrieval": 0.0, "llm": 0.0, "tts": 0.0}
    )
    versions: dict[str, str] = field(
        default_factory=lambda: {"prompt": "", "model": "", "index": "", "git": ""}
    )

    def to_dict(self) -> dict[str, Any]:
        """Convert this trace into a plain JSON-serializable dictionary."""
        return asdict(self)
