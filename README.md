# CSC 440 · Intelligent Systems

Spring 2027, Baldwin Wallace University

Co-instructors: Mick Afaneh and Ken Atchinson

## Start on your own computer

The required tools are free. Start with Python 3.12 or later and a copy of this repository. Most Python activities run offline with the standard library. Install Webots R2025a for the rover work. Install the current stable Ollama and pull only `qwen3:8b` when you reach local model work. The course tested Ollama 0.40.25 and the Q4_K_M model artifact `500a1f067a9f`.

[Setup and smoke test](docs/README.md) · [Unit starter releases](https://github.com/mhafaneh/csc440-intelligent-systems/releases)

If setup problems take more than an hour, stop troubleshooting and contact the instructors for the managed fallback. No hardware purchase, paid API, or textbook purchase is required.

## Starter files

| Unit | Files |
| --- | --- |
| 1 · Search and uncertainty | [Lab 1 grid-search baseline](labs/lab1-search) and [Lab 2 Connect Four, planning, and transition fixtures](labs/lab2-reasoning) |
| 2 · Model integration and guardrails | [Lab 3 benchmark and leakage exercise](labs/lab3-model), [Lab 4 simulated tools and source verification](labs/lab4-tools), and the [midterm code preview](midterm) |
| 3 · Embodied intelligence | [Webots world](rover/world), [rover controller](rover/controller), and [goal validator](rover/validator) |
| 4 · Integration and evaluation | [Seeded scenarios](rover/scenarios) and [batch harness](rover/harness) |

Follow Canvas for deadlines and what to submit. Keep your assignment work in a private repository with instructor access. The labs use runnable code, setup instructions, tests, and evidence about a baseline, result, failure, and limitation. Lab 4 uses its tests and results for that evidence.

Use the [AI-use policy](docs/ai-use-policy.md) and [lab submission template](docs/submission-template.md) to prepare your disclosure and raw run evidence.

AI assistance contributed to drafting and revising starter code and course documentation. The instructor review records the runs used to verify the starter.
