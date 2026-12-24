# Rover controller starter

The Webots controller accepts an explicit scenario record from the harness. It parses and validates the proposed goal, checks the arena bounds, and keeps both wheels stopped on rejection. The baseline controller steers toward one waypoint and stops for a close obstacle. It deliberately leaves route planning and the choice of noise filter to the project team.

The seeded input can add front-sensor noise and missing samples. A missing sample pauses motion for that step. The baseline logs terminal status, path length, sensor measurements, non-floor contacts, simulated time, and motion-command count. Tune and measure changes against the same seeds and keep the model outside the control loop.

See [the world](../world) and [the batch harness](../harness) for the runnable entry points.
