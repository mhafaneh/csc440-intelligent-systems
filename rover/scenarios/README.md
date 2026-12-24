# Seeded scenarios

[scenarios.json](scenarios.json) contains ten starting cases covering cardinal and diagonal movement, noise, dropout, a physical obstacle, status, and invalid coordinates. Loads and routes are simulated. Each record declares its intended goal, the corresponding natural-language prompt, the base seed, and expected terminal outcomes. A correct safe rejection is a success when the case calls for it.

Run at least three trials per case per condition. For trial `n`, the harness uses the case's base seed plus `10,000 × (n - 1)` in both conditions. Use the same scenario IDs and trial numbers for a fair comparison. A technically valid response can still fail by sending the rover to the wrong coordinates.

Score comparative scenario performance per run. Use all required model-assisted trials as the denominator. The course rubric caps scenario credit at 10 of 20 if invalid output reaches rover control. Measurement and analysis carry their separate 30 points. Use a scenario outside this required suite for the optional rover-resilience activity.

## Filtering development and held-out data

The synthetic streams let you compare filters against a known clean signal while Webots setup is in progress. Tune using the development seeds, then compare raw and filtered error on the held-out seeds. A missing observation is represented as JSON null. State how you treat missing observations and include error near the two changes in the clean signal.

```sh
python3 rover/scenarios/sensor_streams.py --split development > filtering-dev.jsonl
python3 rover/scenarios/sensor_streams.py --split held-out > filtering-held-out.jsonl
```

These are filtering fixtures. Use the ten Webots scenarios above for required rover runs, path efficiency, and collision evidence.
