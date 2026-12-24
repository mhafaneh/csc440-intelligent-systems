"""A miniature two-source dataset for the benchmarking leakage exercise."""
from collections import Counter
import random

LABELS = (0, 1, 1, 0, 1, 0, 0, 1)


def events():
    rng = random.Random(440)
    return [
        {"device": f"d{number}", "value": rng.randrange(10), "label": label}
        for number, label in enumerate(LABELS)
        for _ in range(4)
    ]


def score(train, test):
    prior = Counter(row["label"] for row in train).most_common(1)[0][0]
    seen = {row["device"]: row["label"] for row in train}
    return sum(seen.get(row["device"], prior) == row["label"] for row in test) / len(test)


if __name__ == "__main__":
    rows = events()
    random.Random(9).shuffle(rows)
    division = len(rows) * 3 // 4
    train, test = rows[:division], rows[division:]
    print(f"Prepared classifier: train={len(train)} test={len(test)} accuracy={score(train, test):.1%}")
