"""Replay symbolic steps and sample a small seeded transition model."""
import json
from pathlib import Path
import random

TRANSITIONS = {
    "dock": {"advance": ((0.8, "aisle"), (0.2, "dock")), "wait": ((1.0, "dock"),)},
    "aisle": {"advance": ((0.7, "goal"), (0.2, "aisle"), (0.1, "dock")), "wait": ((1.0, "aisle"),)},
    "goal": {"wait": ((1.0, "goal"),)},
}


def apply_action(state, action):
    missing = set(action["requires"]) - state
    if missing:
        raise ValueError(f"Missing preconditions: {sorted(missing)}")
    return (state - set(action["remove"])) | set(action["add"])


def transition(state, action, rng):
    outcomes = TRANSITIONS[state][action]
    return rng.choices([target for _, target in outcomes], [chance for chance, _ in outcomes])[0]


if __name__ == "__main__":
    problem = json.loads(Path(__file__).with_name("planning.json").read_text())
    print("First transition:", sorted(apply_action(set(problem["initial"]), problem["actions"]["walk_to_bench"])))
    rng = random.Random(440)
    state = "dock"
    trace = [state]
    for _ in range(10):
        state = transition(state, "wait" if state == "goal" else "advance", rng)
        trace.append(state)
    print("Starter policy trace:", trace)
