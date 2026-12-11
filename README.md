# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jepijepi44-star/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jepijepi44-star/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver for large weighted graphs in pure Python 3.13 (stdlib only), built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

## Run it

```sh
python3 main.py
```

`main.py` reads one graph from `<input>/<id>.in` and writes the exact MST total weight — or `-1` when the graph is not connected — to `<output>/<id>.out`. The harness tells it where those directories are through `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` (host paths on the process driver, `/input` and `/output` in a container); it falls back to `/input` and `/output` when unset, and to stdin/stdout when there is no input directory.

## How it works

- **Kruskal with iterative union-find.** Edges sorted by weight; union-find with path halving and union by size. Exact Python integers throughout (answers pass 2^63 — one hidden test's answer reaches ~9.1e22), never floats, never truncated.
- **C-level edge build.** The flat parsed ints are turned into `(weight, u, v)` tuples with `zip` over strided slices, which builds the tuples in C instead of a Python-level loop, then one `sorted()` call.
- **Counting sort for tiny weights.** When the largest weight is at most 4096, edges are bucketed by weight instead of comparison-sorted — this is what makes the many-repeated-weights test (weights 1, 2, 3) cheap, roughly twice as fast as sorting there.
- **Early exit.** The Kruskal loop stops the moment `n - 1` tree edges are taken, so on the dense test (390 vertices, 77,865 edges) only 389 unions run after the sort.
- **Fast paths.** `n == 1` answers `0` and `m == 0` answers `-1` without touching the edges. Loops are never taken into the tree (both ends find the same root), parallel edges are kept, and disconnected graphs — including a vertex on no edge — answer `-1` because fewer than `n - 1` unions succeed.

## Test numbers (local)

- Official `grade-local --driver process` (Python 3.13.18): **100/100 points, 7/7 dev examples passed**, L1 regrade reproduced byte for byte.
- Practice test (17,600 vertices, 50,600 edges): **~0.12 s wall including Python startup** (best of 5).
- Random small graphs vs an independent Prim oracle: **1,000 trials, 0 mismatches**, covering loops, parallel edges, disconnected graphs, `n = 1`, `m = 0`, zero weights, and weights near 2^62.
- Synthetic hidden-like suite (8 tests mimicking the hidden tests + practice, best of 5, in-process): entry total **~0.92–1.41 s** vs **~1.10–1.79 s** for a plain reference Kruskal (loop-built tuples, function-call find, no early exit, no counting sort) — about **20% faster overall**, ~2x faster on the repeated-weights test. End-to-end wall incl. startup per test: 0.12–0.15 s, far under the 1.05 s hidden caps.

---

<sub>Entered on [make.fun](https://make.fun/?ref=andika-pratama&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
