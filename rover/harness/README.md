# Webots batch harness

After following [the course setup instructions](../../docs), run:

```sh
python3 rover/harness/run_rover.py --smoke --output smoke.jsonl
python3 rover/harness/run_rover.py --suite --condition manual --scenario diagonal --trials 1 --output pilot.jsonl
python3 rover/harness/run_rover.py --suite --condition both --trials 3 --output comparison.jsonl
```

Use the one-case pilot before the full 60-run comparison. Each case starts a fresh Webots simulation so no previous pose or sensor state carries over. The two conditions differ in how the goal is obtained. The raw proposal, measured times, validator status, target, path length, missing samples, contacts, and motion-command count are recorded when available. An incorrect target or a motion command on a required rejection makes the run fail. Setup or process errors are recorded separately from ordinary scenario failures.

The harness only supplies a goal to the student controller. The rover control loop remains deterministic, and the model has no tool or direct control access. Add your own measurement and analysis for the course evaluation.

To run the combination assessment suite, use the explicit scenario file and retain the result even when an outcome fails:

```sh
python3 rover/harness/run_rover.py --suite --scenario-file rover/scenarios/combination_scenarios.json --condition both --trials 3 --output combinations.jsonl
```

For a pilot, add `--scenario invalid-interleaved --trials 1` and use a new output file. The stored seed, scheduled updates, observed update records, final pose, and dispatch flags allow a verifier to score task and guardrail outcomes separately. Report the three-case smoke separately from assessed runs.
