"""Bot registry for looking up bots by name."""

from parakh.bot.stub import StubBot

REGISTRY: dict[str, type] = {
    "stub": StubBot,
}
