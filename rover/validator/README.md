# Rover goal validator
Model output is a proposal; the deterministic planner/controller retains
authority. `rover_goal.py` allowlists actions, bounds coordinates, checks
types, and rejects unexpected fields. Correct rejection of invalid output
is a guardrail success.
