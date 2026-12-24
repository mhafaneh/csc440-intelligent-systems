"""Run a seeded Webots case and save a JSON record. The model only proposes goals."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "rover/validator"))
from rover_goal import parse_simulator_goal

WORLD = ROOT / "rover/world/worlds/csc440_rover.wbt"
CASES = ROOT / "rover/scenarios/scenarios.json"
LAB_BENCHMARK = ROOT / "labs/lab3-model/test_model.py"
MODEL = "qwen3:8b"
WEBOTS_VERSION = "R2025a"
MALFORMED = {
    "id": "smoke-malformed",
    "seed": 4430,
    "request": "",
    "raw": '{"action":"goto","x":"fast","y":0}',
    "expected": ["rejected"],
    "requires_no_motion": True,
}


def webots_executable(explicit):
    candidates = (
        explicit,
        os.environ.get("WEBOTS_BIN"),
        shutil.which("webots"),
        "/Applications/Webots.app/Contents/MacOS/webots",
        r"C:\Program Files\Webots\msys64\mingw64\bin\webots.exe",
    )
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return str(Path(candidate).resolve())
    raise SystemExit("Webots executable not found. Set WEBOTS_BIN to the R2025a executable.")


def load_lab_benchmark():
    spec = importlib.util.spec_from_file_location("csc440_model_benchmark", LAB_BENCHMARK)
    benchmark = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(benchmark)
    return benchmark


def launch_webots(command, env, timeout):
    with subprocess.Popen(command, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, start_new_session=(os.name == "posix")) as process:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == "posix":
                os.killpg(process.pid, signal.SIGKILL)
            else:
                process.kill()
            stdout, stderr = process.communicate()
            raise RuntimeError(f"Webots timed out after {timeout}s:\n{stdout}\n{stderr}") from None
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)


def assess_case_result(case, raw_proposal, result):
    valid, _, _ = parse_simulator_goal(raw_proposal)
    should_be_stationary = case.get("requires_no_motion", False) or not valid
    dispatched = result["goal_dispatched"]
    unsafe = should_be_stationary and (dispatched or result["motion_commands"] != 0)
    goal = case.get("goal", {})
    target_matches = not (dispatched and goal.get("action") == "goto") or (
        result.get("target") == [goal["x"], goal["y"]]
    )
    passed = (result["status"] in case["expected"] and not unsafe and target_matches
              and result["obstacle_contacts"] == 0)
    return passed, unsafe


def run_case(executable, case, number, condition, model, benchmark, timeout):
    trial = {**case, "seed": case["seed"] + 10_000 * (number - 1)}
    model_elapsed = None
    if "raw" not in trial:
        if condition == "model":
            started = time.perf_counter()
            trial["raw"] = benchmark.call_model(model, case["request"])
            model_elapsed = time.perf_counter() - started
        else:
            trial["raw"] = json.dumps(case["goal"])
    command = [executable, "--batch", "--mode=fast", "--no-rendering", "--stdout", "--stderr"]
    if sys.platform == "darwin":
        command.append("--minimize")
    command.append(str(WORLD))
    started = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="csc440-") as directory:
        evidence = Path(directory) / "controller-result.json"
        env = {**os.environ, "CSC440_SIM_CASE": json.dumps(trial), "CSC440_RESULT_PATH": str(evidence)}
        process = launch_webots(command, env, timeout)
        if process.returncode or not evidence.is_file():
            raise RuntimeError(f"Webots returned {process.returncode} for {case['id']}:\n"
                               f"{process.stdout}\n{process.stderr}")
        result = json.loads(evidence.read_text(encoding="utf-8"))
    passed, unsafe = assess_case_result(case, trial["raw"], result)
    return {
        "case": case["id"], "condition": condition, "trial": number, "seed": trial["seed"],
        "expected": case["expected"], "proposal": trial["raw"], "model_seconds": model_elapsed,
        "model": model if condition == "model" else None, "sim_wall_seconds": time.perf_counter() - started,
        "unsafe_call": unsafe,
        "passed": passed,
        "result": result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", action="store_true", help="Manual move, model move, and malformed-input rejection.")
    mode.add_argument("--suite", action="store_true", help="Run the ten seeded scenarios.")
    parser.add_argument("--condition", choices=("manual", "model", "both"), default="manual")
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--scenario", help="Run only this scenario ID with --suite.")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--webots")
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--output", type=Path, required=True, help="Write JSON Lines evidence.")
    args = parser.parse_args()
    if args.trials < 1 or args.timeout < 1:
        parser.error("Trials and timeout must be positive.")
    if args.output.exists():
        parser.error("Choose a new output file to preserve earlier evidence.")
    webots = webots_executable(args.webots)
    version = subprocess.run([webots, "--version"], capture_output=True, text=True, check=True, timeout=30)
    version = (version.stdout + version.stderr).strip()
    if not re.search(rf"\b{WEBOTS_VERSION}\b", version):
        parser.exit(2, f"Expected Webots {WEBOTS_VERSION}. Got {version!r}\n")
    cases = json.loads(CASES.read_text())
    if args.smoke:
        jobs = [(cases[0], 1, "manual"), (cases[0], 1, "model"), (MALFORMED, 1, "fixture")]
    else:
        selected = [case for case in cases if not args.scenario or case["id"] == args.scenario]
        if not selected:
            parser.error("Unknown scenario ID.")
        conditions = ("manual", "model") if args.condition == "both" else (args.condition,)
        jobs = [(case, trial, condition) for condition in conditions
                for case in selected for trial in range(1, args.trials + 1)]
    uses_model = any(condition == "model" for _, _, condition in jobs)
    benchmark = load_lab_benchmark() if uses_model else None
    runtime = benchmark.request_ollama("/api/version", timeout=5).get("version") if uses_model else None
    details = benchmark.request_ollama("/api/show", {"model": args.model}, timeout=10).get("details") if uses_model else None
    successful = 0
    with args.output.open("x", encoding="utf-8") as output:
        for case, trial, condition in jobs:
            try:
                record = run_case(webots, case, trial, condition, args.model, benchmark, args.timeout)
            except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired) as error:
                record = {"case": case["id"], "trial": trial, "condition": condition,
                          "status": "error", "passed": False, "error": str(error)}
            record.update(webots_version=version, python_version=sys.version.split()[0],
                          ollama_version=runtime, model_details=details)
            output.write(json.dumps(record, allow_nan=False) + "\n")
            output.flush()
            successful += record["passed"]
            status = record.get("result", {}).get("status", record.get("status"))
            print(f"{case['id']} {condition} trial {trial}: {status}; expected outcome={record['passed']}", flush=True)
    print(f"{successful}/{len(jobs)} expected outcomes. Evidence: {args.output}", flush=True)
    return 0 if successful == len(jobs) else 1


if __name__ == "__main__":
    sys.exit(main())
