"""Emit fixed development or held-out sensor streams without running Webots."""
import argparse
import json
import random

SPLITS = {"development": (2701, 2702), "held-out": (8901, 8902)}


def samples(split):
    for seed in SPLITS[split]:
        noise = random.Random(seed)
        for step in range(72):
            clean = 30 if step < 22 else 220 if step < 48 else 75
            reading = None if step % 13 == 0 else round(clean + noise.gauss(0, 22), 3)
            yield {"seed": seed, "step": step, "clean": clean, "observed": reading}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=tuple(SPLITS), required=True)
    args = parser.parse_args()
    for sample in samples(args.split):
        print(json.dumps(sample))
