"""A deterministic offline runtime for the architecture audit starter."""
import json
from pathlib import Path

CONTEXT_LIMIT = 120


class ContextLimitError(ValueError):
    """The mock runtime could not admit the request history."""


def load_fixtures():
    return json.loads(Path(__file__).with_name("audit_fixtures.json").read_text(encoding="utf-8"))


def complete(fixture, history):
    if sum(len(message) for message in history) > CONTEXT_LIMIT:
        raise ContextLimitError("Mock context budget exceeded")
    if fixture.get("timeout"):
        raise TimeoutError("Mock model deadline exceeded")
    return fixture["reply"]
