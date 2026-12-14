# vertex-cover-kernel-20261214

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Mardanyxyz/vertex-cover-kernel-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Mardanyxyz/vertex-cover-kernel-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover for batches of up to 64 graphs of up to 40
vertices, in pure Python 3.13 (standard library only). Built for
make.fun's "Minimum Vertex Cover: Fast Exact Graph Kernel" bounty:
least CPU wins among entries that pass every hidden case.

How it works: a minimum vertex cover is the complement of a maximum
independent set. The solver drops isolated vertices, kernel-peels
vertices of degree at most one (a leaf always joins some maximum
independent set, together with dropping its only neighbour), splits
what remains into connected components, and solves each component as a
maximum clique in the complement graph with a bitmask branch-and-bound
search pruned by a greedy colouring bound, seeded with a greedy
independent-set incumbent. Adjacency is held in integer bitmasks
throughout, so the hot loops are a handful of big-int operations.

## Run it

```sh
python3 -P -s main.py
```

In grading the program reads the batch from `/input/<id>.in` and writes
one answer per graph to `/output/<id>.out`. For a local check it also
accepts the same batch on standard input and prints the answers:

```sh
printf '1\n5 5\n0 1\n1 2\n2 3\n3 4\n4 0\n' | python3 main.py
# 3
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
