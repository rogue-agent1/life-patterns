#!/usr/bin/env python3
"""life_patterns - Game of Life with pattern library."""
import argparse, sys, time

PATTERNS = {
    "glider": [(0,1),(1,2),(2,0),(2,1),(2,2)],
    "blinker": [(1,0),(1,1),(1,2)],
    "toad": [(1,1),(1,2),(1,3),(2,0),(2,1),(2,2)],
    "beacon": [(0,0),(0,1),(1,0),(2,3),(3,2),(3,3)],
    "pulsar": [(r,c) for r in [2,7] for c in [4,5,6,10,11,12]] +
              [(r,c) for r in [4,5,6,10,11,12] for c in [2,7,9,14]] +
              [(r,c) for r in [4,5,6,10,11,12] for c in [2,7,9,14]],
    "rpentomino": [(0,1),(0,2),(1,0),(1,1),(2,1)],
    "lwss": [(0,1),(0,4),(1,0),(2,0),(2,4),(3,0),(3,1),(3,2),(3,3)],
    "gosper": [(0,24),(1,22),(1,24),(2,12),(2,13),(2,20),(2,21),(2,34),(2,35),
               (3,11),(3,15),(3,20),(3,21),(3,34),(3,35),(4,0),(4,1),(4,10),(4,16),(4,20),(4,21),
               (5,0),(5,1),(5,10),(5,14),(5,16),(5,17),(5,22),(5,24),
               (6,10),(6,16),(6,24),(7,11),(7,15),(8,12),(8,13)],
}

def step(cells, w, h):
    counts = {}
    for r, c in cells:
        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                if dr == 0 and dc == 0: continue
                nr, nc = (r+dr)%h, (c+dc)%w
                counts[(nr,nc)] = counts.get((nr,nc), 0) + 1
    new = set()
    for pos, cnt in counts.items():
        if cnt == 3 or (cnt == 2 and pos in cells): new.add(pos)
    return new

def render(cells, w, h):
    grid = [["." for _ in range(w)] for _ in range(h)]
    for r, c in cells:
        if 0 <= r < h and 0 <= c < w: grid[r][c] = "█"
    return "\n".join("".join(row) for row in grid)

def main():
    p = argparse.ArgumentParser(description="Game of Life patterns")
    p.add_argument("pattern", choices=list(PATTERNS.keys()))
    p.add_argument("-g","--generations", type=int, default=20)
    p.add_argument("-W","--width", type=int, default=40)
    p.add_argument("-H","--height", type=int, default=20)
    p.add_argument("-d","--delay", type=float, default=0.2)
    p.add_argument("--ox", type=int, default=5)
    p.add_argument("--oy", type=int, default=5)
    a = p.parse_args()
    cells = set((r+a.oy, c+a.ox) for r, c in PATTERNS[a.pattern])
    for gen in range(a.generations):
        sys.stdout.write(f"\033[2J\033[HGen {gen} ({len(cells)} cells)\n")
        print(render(cells, a.width, a.height))
        cells = step(cells, a.width, a.height)
        time.sleep(a.delay)

if __name__ == "__main__": main()
