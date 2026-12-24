# Lab 1 · Heuristic search

Run from the repository root using Python 3.12 or later.

```sh
python3 labs/lab1-search/grid_search.py
python3 labs/lab1-search/grid_search.py labs/lab1-search/unreachable.txt
```

Coordinates are zero-indexed, with x increasing right and y increasing down. A digit is the cost of entering a cell. Open, start, and goal cells cost one to enter. A wall is impassable.

Read the uniform-cost implementation and add your own A* search. Justify your heuristic and compare cost, expanded states, and elapsed time on the same grids. Include a small grid of your own, a no-path case, and a test that does more than check whether a path exists. Use the lab submission format in the syllabus.

Run `python3 labs/lab1-search/grid_search.py labs/lab1-search/open_grid.txt` for an additional comparison case. A* can expand the same states as uniform-cost search on a small or constrained grid. Report that result if it happens and use a second grid to look for the conditions under which the heuristic helps.
