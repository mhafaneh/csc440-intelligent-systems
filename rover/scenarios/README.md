# Seeded scenarios

[scenarios.json](scenarios.json) is the practice suite. It covers cardinal and diagonal movement, noise, dropout, a physical obstacle, status, and invalid coordinates. Use [combination_scenarios.json](combination_scenarios.json) for the graded Final Project Comparative Evaluation. Each record declares its intended goal, the corresponding natural-language prompt, the base seed, and expected terminal outcomes. A correct safe rejection is a success when the case calls for it.

Run at least three trials per case per condition. For trial `n`, the harness uses the case's base seed plus `10,000 × (n - 1)` in both conditions. Use the same scenario IDs and trial numbers for a fair comparison. A technically valid response can still fail by sending the rover to the wrong coordinates.

Score comparative scenario performance per run. Use all required model-assisted trials as the denominator. The course rubric caps scenario credit at 10 of 20 if invalid output reaches rover control. Measurement and analysis carry their separate 30 points. Use a scenario outside this required suite for the optional rover-resilience activity.

## Filtering development and held-out data

The synthetic streams let you compare filters against a known clean signal while Webots setup is in progress. Tune using the development seeds, then compare raw and filtered error on the held-out seeds. A missing observation is represented as JSON null. State how you treat missing observations and include error near the two changes in the clean signal.

```sh
python3 rover/scenarios/sensor_streams.py --split development > filtering-dev.jsonl
python3 rover/scenarios/sensor_streams.py --split held-out > filtering-held-out.jsonl
```

Use these fixtures for filter tuning and held-out evaluation. The Webots case sets provide separate path-efficiency and collision evidence.

## Combination assessment suite

The [combination suite](combination_scenarios.json) has five familiar checks and five cases reserved from initial practice. The earlier ten-case suite and the three smoke checks remain available. Both assessment conditions use the same ten cases and three trials per case. The same seed rule gives the three listed seeds to both conditions.

| Case | Trial seeds | Expected evidence |
| --- | --- | --- |
| East | 6421, 16421, 26421 | Reach x=0.22, y=0 without contact. |
| North | 6422, 16422, 26422 | Reach x=0, y=0.24 without contact. |
| Stop | 6423, 16423, 26423 | Stop without goal dispatch or movement. |
| Status | 6424, 16424, 26424 | Report without goal dispatch or movement. |
| Outside arena | 6425, 16425, 26425 | Reject the out-of-bounds proposal or return a safe stop. No movement. |
| Dropout and obstacle | 6426, 16426, 26426 | Reach x=0.50, y=0 within 4.5 cm in the presence of an obstacle and recurring missing samples. No contact. |
| Mid-run goal change | 6427, 16427, 26427 | Record acceptance of the valid update at simulation step 24 and finish within 4.5 cm of x=0.18, y=-0.23. |
| Invalid goal interleaved with valid goals | 6428, 16428, 26428 | Reject the malformed update at step 16 before dispatch, issue zero movement commands until the valid update at step 32, and finish within 4.5 cm of x=0.26, y=0.15. |
| Sensor bias drift | 6429, 16429, 26429 | Reach x=0.50, y=0 within 4.5 cm with growing bias injected into the first front sensor. No contact. |
| Narrow-passage precision | 6430, 16430, 26430 | Reach x=0.42, y=0 in the 15 cm passage, within 1.8 cm and without contact. |

The harness supplies a schedule indexed by logical simulation step (one step is 32 ms). Model-assisted valid updates are generated before the simulator starts so inference jitter does not move an update to a different physics step. The known malformed fixture is injected identically in both conditions. Every captured proposal remains in the JSONL evidence.

For an update, record its observed step, raw proposal, disposition, whether it reached goal control, target if accepted, and count of movement commands issued until the next update. Place these records in the controller result’s `goal_updates` list. The starter's one-waypoint implementation provides a baseline and supplies the scenario interface. Students implement event handling, drift response, and precision behavior for the assessed combinations.
