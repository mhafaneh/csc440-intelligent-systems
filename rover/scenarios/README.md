# Seeded scenarios

[scenarios.json](scenarios.json) contains ten starting cases covering cardinal and diagonal movement, noise, dropout, a physical obstacle, status, and invalid coordinates. Loads and routes are simulated. Each record declares its intended goal, the corresponding natural-language prompt, the base seed, and expected terminal outcomes. A correct safe rejection is a success when the case calls for it.

Run at least three trials per case per condition. For trial `n`, the harness uses the case's base seed plus `10,000 × (n - 1)` in both conditions. Use the same scenario IDs and trial numbers for a fair comparison. A technically valid response can still fail by sending the rover to the wrong coordinates.

Score comparative scenario performance per run. Use all required model-assisted trials as the denominator. The course rubric caps scenario credit at 10 of 20 if invalid output reaches rover control. Measurement and analysis carry their separate 30 points. Use a scenario outside this required suite for the optional rover-resilience activity.
