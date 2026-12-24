"""Deliberately brittle toy integration for the architecture and debugging audit."""
import argparse
import json
from pathlib import Path


def preview_integration(raw_reply):
    """Return a simulated command for inspection. Nothing is dispatched."""
    parsed = json.loads(raw_reply.strip())
    return {"proposal": parsed["action"], "x": parsed.get("x", 0), "y": parsed.get("y", 0)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", nargs="?", choices=("valid", "malformed", "out-of-bounds"), default="valid")
    args = parser.parse_args()
    fixtures = json.loads(Path(__file__).with_name("audit_fixtures.json").read_text())
    print(json.dumps(preview_integration(fixtures[args.fixture]), indent=2))
