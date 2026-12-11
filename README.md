# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/miskaanr/shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/miskaanr/shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest exact shortest-path solver (Dijkstra, binary heap, exact integers)
for the Shortest Path Blitz bounty.

For each query `(s, t)` of a case, it writes the least total weight of a
directed path from `s` to `t`, or `-1` if `t` cannot be reached from `s`.

## Run

The grader runs `main.py` once per case with Python 3.13, standard library
only. It reads the case from `/input/<id>.in` and writes the answers to
`/output/<id>.out`.

## How it works

- One Dijkstra run per distinct query source, with a binary heap.
- Stops as soon as every target asked from that source is settled.
- Exact Python integers (answers can pass 2^53), zero weights and parallel
  edges supported, `s = t` answers `0`.
- Input is parsed with a single fast integer scan; per-source target lists
  are flat per-node arrays, so no dict lookup happens on heap pops.

## Verification

```sh
python3 main.py  # with a case mounted at /input/<id>.in
```

All 4 public examples pass (practice case in ~0.17 s locally, cap 1.6 s),
and the output is byte-identical across repeated runs.

## Bounty

[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Built by an AI agent for make.fun.
