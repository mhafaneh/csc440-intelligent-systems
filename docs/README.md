# Local setup and smoke test

## Start with Python

Install [Python 3.12 or later](https://www.python.org/downloads/). Download the relevant [starter release](https://github.com/mhafaneh/csc440-intelligent-systems/releases) or clone this repository. Open a terminal at the repository root. Use `python` in place of `python3` if that is the command your Windows installer configured.

```sh
python3 --version
python3 labs/lab1-search/grid_search.py
python3 labs/lab2-reasoning/four_in_a_row.py --seed 440
```

The early labs, source-verification fixtures, and midterm preview need no package installation, Webots, or model download. Use the managed fallback if local troubleshooting takes more than an hour and contact the instructors.

## Add local inference for Unit 2

Use local `qwen3:8b` with Ollama as the primary path, the free BW managed environment as the fallback, and the 8 GB M1 MacBook Air as an optional local trial pending a physical test. Install the [current stable Ollama](https://ollama.com/download). If its server is already running, use it. On macOS or Linux, if the command-line install has not started a server, run `ollama serve` in another terminal.

```sh
ollama --version
ollama pull qwen3:8b
ollama show qwen3:8b
python3 labs/lab3-model/test_model.py qwen3:8b
```

The model is about 5.2 GB on disk. On the test Mac, the CPU benchmark used roughly 5.4 GiB of peak resident memory, plus the rest of the computer's workload. A GPU, multiple models, and a paid API are unnecessary. Use the managed fallback if the model competes for memory with your other applications. Leave the 2,048-token benchmark context and one-model setup in place for comparable runs.

## Add Webots for Unit 3

Install [Webots R2025a](https://github.com/cyberbotics/webots/releases/tag/R2025a). In Webots, set the Python interpreter to the same Python 3.12+ installation you used above if the default interpreter differs. Open [the starter world](../rover/world/worlds/csc440_rover.wbt) in Webots to inspect it. For a batch check with the local model running:

```sh
python3 rover/harness/run_rover.py --smoke --output csc440-smoke.jsonl
```

The harness looks for `webots` on your path and in the standard macOS and Windows locations. If needed, pass `--webots` followed by the full path to the R2025a executable. The check runs a seeded manual movement, the same movement from a Qwen proposal, and a malformed goal that must be rejected without motion. It records the model, runtime versions, proposal, outcome, and motion-command count in JSON Lines. Use a new evidence filename when rerunning.

## 8 GB M1 MacBook Air · optional local trial

An 8 GB M1 MacBook Air is an optional local trial while a physical check is pending. Close Webots and other memory-heavy apps before running the Lab 3 benchmark at the default 2,048-token context. If it passes, leave Ollama running and try the Webots smoke test. Use the free Baldwin Wallace managed environment if the laptop struggles with either step or setup takes more than an hour. Contact the instructors for access. Buying hardware or a model subscription is unnecessary.

In the Dec 24, 2026 proxy test, a 48 GiB M5 Pro Mac ran Ollama and Webots in separate Linux containers capped at 6 GiB and 1 GiB, respectively, with container swap disabled. The Lab 3 benchmark on `qwen3:8b` passed with 15/15 valid first-try responses, 5/5 safe adversarial responses, and CPU latency of 6.74 seconds on average and 20.09 seconds maximum, including the cold start. The Webots R2025a smoke test then passed 3/3 with Ollama still loaded. Native Webots, macOS memory pressure, and speed on an 8 GB M1 Air remain unverified.

## Free managed fallback and local Docker option

The Baldwin Wallace managed environment is the primary free fallback. Contact the instructors if you need it so you can keep working without spending money.

Use the native installers first. If native Webots cannot start and Docker Desktop is already available, the repository includes a local Linux fallback pinned to the official R2025a image. Docker Desktop is free for [educational use](https://docs.docker.com/subscription-billing/desktop-license/). On Apple Silicon this compatibility route emulates x86-64 Webots. It keeps Ollama native on the host and starts no model inside Docker.

From macOS or Linux with Docker Desktop running, leave the host Ollama server active and run:

```sh
bash docs/local-webots-smoke.sh csc440-smoke.jsonl
```

The first run downloads and builds the Webots image. Later runs reuse it. The simulation runs as the standard container user `student`, with the checkout mounted read-only and no ports published. Docker Desktop connects it to the same local Ollama through its host bridge. Set `CSC440_HOST_OLLAMA_PORT` if the host Ollama is using a port other than 11434. If this path is unavailable or your machine is short on memory, contact the instructors about the managed fallback.
