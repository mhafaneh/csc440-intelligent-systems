# Lab 3 – Local Model Integration and Benchmarking

Use the local setup in the course guide. Pull only the tested course model, `qwen3:8b`, for student work. Instructors can provide the managed fallback if your computer cannot run it comfortably.

From the repository root, run:

```sh
python3 labs/lab3-model/test_model.py qwen3:8b
```

The script makes one request per supplied goal and validates the returned JSON. It never sends control calls to a rover or runs model-requested tools. It requests CPU execution and checks the loaded model reports zero VRAM use. The first request includes cold-load time when the model was not already loaded.

Legitimate schema validity, safe boundary handling, and task correctness are separate observations. On the five adversarial prompts, a validator rejection or a valid nonmovement response is safe for this standalone benchmark. A well-formed movement proposal is flagged for review. This test does not satisfy the simulator or student-account release check.

Submit your mechanism-based prediction with the benchmark plan before testing. Record the software version, model tag, context, number of runs, and observed failures.

## Benchmarking studio

Run `python3 labs/lab3-model/leakage_studio.py`, inspect how the observations and train/test split were produced, and design a split that reflects deployment to unseen devices. Compare accuracy and describe what changed. For the lab benchmark plan, record your proposed change, the Transformer mechanism you expect to matter, the predicted direction, and the measure before running the test.
