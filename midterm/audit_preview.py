"""Deliberately brittle toy integration for the architecture and debugging audit."""
import argparse
import json

from replay_runtime import complete, load_fixtures


def preview_integration(raw_reply):
    """Return a simulated command for inspection. Nothing is dispatched."""
    parsed = json.loads(raw_reply.strip())
    return {"proposal": parsed["action"], "x": parsed.get("x", 0), "y": parsed.get("y", 0)}


def audit_case(fixture):
    return preview_integration(complete(fixture, fixture["history"]))


if __name__ == "__main__":
    fixtures = load_fixtures()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", nargs="?", choices=tuple(fixtures), default="valid")
    args = parser.parse_args()
    print(json.dumps(audit_case(fixtures[args.fixture]), indent=2))
