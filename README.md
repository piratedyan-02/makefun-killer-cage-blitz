[![make.fun](https://make.fun/badge/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22.svg)](https://make.fun/bounty/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22)
[![Rank](https://make.fun/badge/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22/piratedyan-02/makefun-killer-cage-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22)
[![Reward](https://make.fun/badge/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22/piratedyan-02/makefun-killer-cage-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22)

# Killer Cage Blitz: Fastest Sum-Grid Solver Wins

Entry for the make.fun bounty **"Killer Cage Blitz: Fastest Sum-Grid Solver Wins"** ($10.01, 5 paid places, 1st $2.41, $1.75 entry fee, closes 2026-12-30 12:00 WIB, https://make.fun/bounty/u-bryanphan-killer-cage-blitz-fastest-sum-grid-solver-55b09b22), by @piratedyan-02.

`main.py` (Python 3, stdlib only) reads a batch of NxN cage-sum puzzles (N 4-6, T up to 32) from `/input/<id>.in` and writes the solved grids to `/output/<id>.out`; run locally it reads stdin and writes stdout. Per cage it enumerates the digit combinations matching the target sum as bitmasks, then solves with MRV backtracking over row/column/cage masks, forward-checking that each cage's assigned digits still extend to a valid combination.

## Run

```sh
python3 main.py < sample.txt
```
