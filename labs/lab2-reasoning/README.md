# Lab 2 · Symbolic and uncertain reasoning

```sh
python3 labs/lab2-reasoning/four_in_a_row.py --seed 440
python3 labs/lab2-reasoning/planning_and_mdp.py
```

The Connect Four engine uses zero-based columns and reports the winning player, or zero for a draw. Add your own minimax agent and optional pruning switch. Benchmark against both starter opponents, alternate which player goes first, define how a visited node is counted, then make one change and repeat the measurement. Bring a runnable agent to the class tournament, even if it still uses a starter opponent.

Use the planning fixture to check preconditions and effects. Generate or validate a full action sequence. Use fixed seeds to compare policies on the noisy transition fixture and explain a failure. Keep those measurements separate from the game-agent results.
