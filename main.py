import sys
from collections import deque

def solve_one(rows, R, C):
    # locate S/E, build wall bytes
    s = e = -1
    grid = bytearray()
    for r, row in enumerate(rows):
        b = row.encode() if isinstance(row, str) else row
        if s < 0:
            i = b.find(b'S')
            if i >= 0: s = r * C + i
        if e < 0:
            i = b.find(b'E')
            if i >= 0: e = r * C + i
        grid += b
    if s < 0 or e < 0:
        return -1
    # bidirectional BFS
    dist_f = [-1] * (R * C); dist_b = [-1] * (R * C)
    dist_f[s] = 0; dist_b[e] = 0
    front_f = [s]; front_b = [e]
    WALL = 35  # '#'
    while front_f and front_b:
        # expand smaller frontier
        if len(front_f) <= len(front_b):
            nxt = []
            for u in front_f:
                d = dist_f[u] + 1
                x = u % C
                # neighbors
                if x > 0:
                    v = u - 1
                    if grid[v] != WALL and dist_f[v] < 0:
                        if dist_b[v] >= 0: return d + dist_b[v]
                        dist_f[v] = d; nxt.append(v)
                if x < C - 1:
                    v = u + 1
                    if grid[v] != WALL and dist_f[v] < 0:
                        if dist_b[v] >= 0: return d + dist_b[v]
                        dist_f[v] = d; nxt.append(v)
                v = u - C
                if v >= 0 and grid[v] != WALL and dist_f[v] < 0:
                    if dist_b[v] >= 0: return d + dist_b[v]
                    dist_f[v] = d; nxt.append(v)
                v = u + C
                if v < R * C and grid[v] != WALL and dist_f[v] < 0:
                    if dist_b[v] >= 0: return d + dist_b[v]
                    dist_f[v] = d; nxt.append(v)
            front_f = nxt
        else:
            nxt = []
            for u in front_b:
                d = dist_b[u] + 1
                x = u % C
                if x > 0:
                    v = u - 1
                    if grid[v] != WALL and dist_b[v] < 0:
                        if dist_f[v] >= 0: return d + dist_f[v]
                        dist_b[v] = d; nxt.append(v)
                if x < C - 1:
                    v = u + 1
                    if grid[v] != WALL and dist_b[v] < 0:
                        if dist_f[v] >= 0: return d + dist_f[v]
                        dist_b[v] = d; nxt.append(v)
                v = u - C
                if v >= 0 and grid[v] != WALL and dist_b[v] < 0:
                    if dist_f[v] >= 0: return d + dist_f[v]
                    dist_b[v] = d; nxt.append(v)
                v = u + C
                if v < R * C and grid[v] != WALL and dist_b[v] < 0:
                    if dist_f[v] >= 0: return d + dist_f[v]
                    dist_b[v] = d; nxt.append(v)
            front_b = nxt
    return -1

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    T = int(next(it))
    out = []
    for _ in range(T):
        try:
            R = int(next(it)); C = int(next(it))
        except StopIteration:
            break
        rows = [next(it) for _ in range(R)]
        out.append(str(solve_one(rows, R, C)))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()

# dual-mode: file harness (/input/*.in -> /output/*.out) when present
import os
if os.path.isdir("/input"):
    _files = [f for f in sorted(os.listdir("/input")) if f.endswith(".in")]
    if _files:
        os.makedirs("/output", exist_ok=True)
        for _f in _files:
            _data = open(os.path.join("/input", _f), "rb").read().split()
            if not _data:
                continue
            _it = iter(_data); _T = int(next(_it)); _out = []
            for _ in range(_T):
                _R = int(next(_it)); _C = int(next(_it))
                _rows = [next(_it) for _ in range(_R)]
                _out.append(str(solve_one(_rows, _R, _C)))
            open(os.path.join("/output", _f[:-3] + ".out"), "w").write("\n".join(_out) + "\n")
        raise SystemExit(0)
