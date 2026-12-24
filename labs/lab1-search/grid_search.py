"""A runnable uniform-cost baseline for the grid-search lab."""
import argparse
from heapq import heappop, heappush
from pathlib import Path
import time


def load_grid(path):
    rows = path.read_text().splitlines()
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Expected a rectangular grid")
    if any(cell not in "SG.#23456789" for row in rows for cell in row):
        raise ValueError("Unknown grid character")
    starts = [(x, y) for y, row in enumerate(rows) for x, cell in enumerate(row) if cell == "S"]
    goals = [(x, y) for y, row in enumerate(rows) for x, cell in enumerate(row) if cell == "G"]
    if len(starts) != 1 or len(goals) != 1:
        raise ValueError("Place exactly one S and one G")
    return rows, starts[0], goals[0]


def neighbors(rows, position):
    x, y = position
    for nx, ny in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
        if 0 <= ny < len(rows) and 0 <= nx < len(rows[0]) and rows[ny][nx] != "#":
            cell = rows[ny][nx]
            yield (nx, ny), int(cell) if cell.isdigit() else 1


def uniform_cost(rows, start, goal):
    frontier = [(0, start)]
    best = {start: 0}
    parent = {}
    expanded = 0
    while frontier:
        cost, position = heappop(frontier)
        if cost != best[position]:
            continue
        expanded += 1
        if position == goal:
            path = [goal]
            while path[-1] != start:
                path.append(parent[path[-1]])
            return cost, expanded, list(reversed(path))
        for neighbor, step_cost in neighbors(rows, position):
            candidate = cost + step_cost
            if neighbor not in best or candidate < best[neighbor]:
                best[neighbor] = candidate
                parent[neighbor] = position
                heappush(frontier, (candidate, neighbor))
    return None, expanded, []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grid", nargs="?", type=Path, default=Path(__file__).with_name("weighted.txt"))
    args = parser.parse_args()
    rows, start, goal = load_grid(args.grid)
    began = time.perf_counter()
    cost, expanded, path = uniform_cost(rows, start, goal)
    print(f"cost={cost} expanded={expanded} elapsed_ms={(time.perf_counter() - began) * 1000:.3f}")
    print(f"path={path}")


if __name__ == "__main__":
    main()
