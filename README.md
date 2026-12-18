# u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/androyesfernandez/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/androyesfernandez/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source shortest paths for up to 32 road networks per test, written for
least CPU time in pure Python 3.13 (standard library only). The whole input is
parsed in one pass into a flat integer list, and each map's edges are packed
into a single integer per road — `(target << 20) | weight` — in an adjacency
list of lists. The solver adapts per map: large maps are sampled, and when the
median road weight is small a dict-bucket Dial variant runs (buckets keyed by
distance, a small heap over the distinct distance keys, zero-weight relaxations
appended to the bucket currently being processed); otherwise a binary-heap
Dijkstra with heap entries packed as `(distance << 13) | node` does the work.
Reachable count and distance sum are accumulated as each node settles, with an
early exit once every node is settled.

Run it with:

```sh
python3 -P -s main.py
```

It reads the single `/input/<id>.in` file and writes `/output/<id>.out`, one
line per map: the number of nodes reachable from the nearest hub, a space, and
the sum of their shortest distances. For local testing, the input and output
directories can be overridden with the `MF_IN` and `MF_OUT` environment
variables.

<sub>Entered on [make.fun](https://make.fun/r/ktpzxevq)</sub>
