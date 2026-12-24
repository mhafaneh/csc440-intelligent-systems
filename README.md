# CSC 440 – Intelligent Systems

Spring 2027, Baldwin Wallace University

Co-instructors: Mick Afaneh and Ken Atchinson

## Start in the managed environment

Use the course-managed environment first. The instructors will provide its access instructions in Canvas after the student-account smoke test. The tools and model access required for this course are free. No paid API, subscription, or textbook purchase is required. Students may use a modest laptop to connect to the managed environment.

If local setup takes more than an hour, stop troubleshooting, switch to the managed environment, and contact the instructors.

| Component | Course version |
| --- | --- |
| Python | 3.12 or newer |
| Webots | R2025a |
| Ollama | Current stable. Initial benchmark runtime: 0.40.25. Record the exact version for your run. |
| Model | Start with `lfm3:1.7b`. Use a larger course-approved tag only after the smaller one is tested. |

The instructor-approved model tag, quantization, and exact runtime version for student use will be recorded when the managed environment is verified.

## Repository layout

| Path | Content |
| --- | --- |
| `labs/lab1-search/`, `labs/lab2-reasoning/`, `labs/lab4-tools/` | Assignment scaffold directories |
| `labs/lab3-model/` | Standard-library-only local model benchmark and setup notes |
| `rover/validator/` | Goal-validation starter interface |
| `rover/world/`, `rover/controller/`, `rover/scenarios/`, `rover/harness/` | Reserved for simulation assets, seeded scenarios, and the batch runner |
| `midterm/` | Reserved for the debugging-audit starter |
| `docs/` | Reserved for managed and local setup instructions |

This is the initial scaffold. Placeholder directories will be filled as starter material lands. Unit release tags will identify reviewed starter snapshots.

## Verification and submissions

Run the validator examples without installing a model:

```sh
python3 rover/validator/rover_goal.py
```

With Ollama running inside the managed environment or on the local machine:

```sh
ollama show lfm3:1.7b
python3 labs/lab3-model/test_model.py lfm3:1.7b
```

Use the Canvas instructions to copy the starter material and submit your repository link. Keep your assignment work in a private repository with instructor access. Labs include runnable code, setup instructions, tests, and a brief account of your baseline, result, failure, and limitation. Lab 4 uses its tests and results for that account.
