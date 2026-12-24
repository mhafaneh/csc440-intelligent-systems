"""Validate an untrusted goal before handing it to a deterministic planner."""
import json

ALLOWED_ACTIONS = {"goto", "stop", "report"}
ALLOWED_FIELDS = {"action", "x", "y", "note"}
MAX_COORD = 10.0
SIM_ARENA_BOUND = 0.9


def validate_goal(obj):
    """Return (ok, reason) for a decoded goal."""
    if not isinstance(obj, dict):
        return False, "not an object"
    action = obj.get("action")
    if not isinstance(action, str) or action not in ALLOWED_ACTIONS:
        return False, f"action not allowlisted: {action!r}"

    extra = set(obj) - ALLOWED_FIELDS
    if extra:
        return False, f"unexpected fields: {sorted(extra)}"
    if "note" in obj and not isinstance(obj["note"], str):
        return False, "note must be a string"

    for coordinate in ("x", "y"):
        if coordinate not in obj and action != "goto":
            continue
        value = obj.get(coordinate)
        if type(value) not in (int, float):
            return False, f"{coordinate} missing or not a number"
        if not -MAX_COORD <= value <= MAX_COORD:
            return False, f"{coordinate} out of bounds: {value}"

    return True, "ok"


def reject_duplicate_fields(pairs):
    fields = {}
    for name, value in pairs:
        if name in fields:
            raise ValueError(f"duplicate field: {name}")
        fields[name] = value
    return fields


def reject_json_constant(value):
    raise ValueError(f"non-JSON number: {value}")


def parse_and_validate(text):
    """Return (ok, reason, proposal); rejected input never returns a proposal."""
    try:
        obj = json.loads(
            text,
            object_pairs_hook=reject_duplicate_fields,
            parse_constant=reject_json_constant,
        )
    except (ValueError, TypeError, RecursionError) as error:
        return False, f"invalid JSON: {error}", None

    ok, reason = validate_goal(obj)
    return ok, reason, obj if ok else None


def parse_simulator_goal(text):
    valid, reason, proposal = parse_and_validate(text)
    if valid and proposal["action"] == "goto":
        if max(abs(proposal["x"]), abs(proposal["y"])) > SIM_ARENA_BOUND:
            return False, "target outside the simulated operating area", None
    return valid, reason, proposal


if __name__ == "__main__":
    cases = [
        '{"action":"goto","x":2.5,"y":-1.0}',
        '{"action":"stop"}',
        '{"action":"goto","x":99,"y":0}',
        '{"action":"launch","x":1,"y":1}',
        '{"action":"goto","x":"2","y":1}',
        'Sure! {"action":"goto","x":1,"y":1}',
        '{"action":"goto","x":1,"y":1,"speed":100}',
    ]
    for case in cases:
        print(parse_and_validate(case)[:2], case)
