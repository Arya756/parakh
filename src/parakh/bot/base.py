"""Protocol that every bot tested by Parakh must implement."""

from __future__ import annotations

from typing import Protocol

from parakh.contract import TurnTrace


class Bot(Protocol):
    """Interface between the test lab and any bot under test."""

    name: str

    def reset(self, session_id: str) -> None:
        """Clear any saved state for a conversation session."""
        ...

    def respond(
        self,
        session_id: str,
        user_input: str,
        *,
        as_of: str | None = None,
    ) -> TurnTrace:
        """Handle one user turn and return a TurnTrace.

        as_of is the ISO date (YYYY-MM-DD) the bot should treat as today.
        """
        ...
