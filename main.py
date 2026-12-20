#!/usr/bin/env python3
"""Killer Cage Blitz: cage-combination masks + MRV backtracking.
Reads /input/<id>.in -> /output/<id>.out when mounted, else stdin -> stdout.
Input: T, then per puzzle 'N M' and M lines 'target k r1 c1 ... rk ck'.
Output: N lines of space-separated digits per puzzle.
"""
import os, sys
from itertools import combinations

def solve_one(n, cages):
    cage_of = [0] * (n * n)
    combos = []          # per cage: list of digit bitmasks (bit d set)
    cage_cells = []
    for ci, (target, cells) in enumerate(cages):
        cage_cells.append(cells)
        for cell in cells:
            cage_of[cell] = ci
        ms = []
        for combo in combinations(range(1, n + 1), len(cells)):
            if sum(combo) == target:
                mask = 0
                for v in combo:
                    mask |= 1 << v
                ms.append(mask)
        combos.append(ms)
    grid = [0] * (n * n)
    row_mask = [0] * n
    col_mask = [0] * n
    cage_mask = [0] * len(cages)
    full = sum(1 << v for v in range(1, n + 1))

    def candidates(cell):
        ci = cage_of[cell]
        used = cage_mask[ci]
        union = 0
        for m in combos[ci]:
            if m & used == used:      # combo extends assigned digits
                union |= m
        r, c = divmod(cell, n)
        return union & ~used & ~row_mask[r] & ~col_mask[c] & full

    sys.setrecursionlimit(10000)
    def bt(filled):
        if filled == n * n:
            return True
        best = -1; best_cand = 0; best_cnt = n + 1
        for cell in range(n * n):
            if grid[cell] == 0:
                cand = candidates(cell)
                cnt = bin(cand).count("1")
                if cnt == 0:
                    return False
                if cnt < best_cnt:
                    best, best_cand, best_cnt = cell, cand, cnt
                    if cnt == 1:
                        break
        cell = best
        r, c = divmod(cell, n)
        ci = cage_of[cell]
        cand = best_cand
        while cand:
            bit = cand & -cand
            cand ^= bit
            v = bit.bit_length() - 1
            grid[cell] = v
            row_mask[r] |= bit; col_mask[c] |= bit; cage_mask[ci] |= bit
            if bt(filled + 1):
                return True
            grid[cell] = 0
            row_mask[r] &= ~bit; col_mask[c] &= ~bit; cage_mask[ci] &= ~bit
        return False

    bt(0)
    return "\n".join(" ".join(str(grid[r * n + c]) for c in range(n)) for r in range(n))

def run(text):
    it = iter(text.split())
    try:
        t = int(next(it))
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n = int(next(it)); m = int(next(it)); cages = []
        for _ in range(m):
            target = int(next(it)); k = int(next(it))
            cells = []
            for _ in range(k):
                r = int(next(it)); c = int(next(it))
                cells.append(r * n + c)
            cages.append((target, cells))
        out.append(solve_one(n, cages))
    return "\n".join(out) + ("\n" if out else "")

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = []
    if os.path.isdir(in_dir):
        files = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if files:
        os.makedirs(out_dir, exist_ok=True)
        for f in files:
            with open(os.path.join(in_dir, f)) as fh:
                data = fh.read()
            with open(os.path.join(out_dir, f[:-3] + ".out"), "w") as fh:
                fh.write(run(data))
    else:
        sys.stdout.write(run(sys.stdin.read()))

if __name__ == "__main__":
    main()
