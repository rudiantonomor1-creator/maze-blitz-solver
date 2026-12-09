# 64-Maze Blitz solver: bitset BFS with Python big integers.
# Each maze becomes one big int (one bit per cell, wall padding on both
# sides of every row so horizontal shifts never wrap). One BFS level is
# four shifts + masks, all executed in C. Reads /input/<id>.in and writes
# /output/<id>.out; falls back to stdin/stdout for the public sample.
import os
import sys

TRANS = bytes.maketrans(b".#SE", b"1011")


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = lines[idx].split()
        r = int(r)
        c = int(c)
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        w = c + 2
        blob = b"0" + b"00".join(rows) + b"0"
        open_mask = int(blob.translate(TRANS), 2)
        so = blob.find(b"S")
        eo = blob.find(b"E")
        start = (r - 1 - so // w) * w + (c + 1 - so % w)
        end = (r - 1 - eo // w) * w + (c + 1 - eo % w)
        frontier = 1 << start
        end_bit = 1 << end
        visited = frontier
        dist = 0
        ans = -1
        while frontier:
            if frontier & end_bit:
                ans = dist
                break
            frontier = ((frontier << 1) | (frontier >> 1)
                        | (frontier << w) | (frontier >> w)) & open_mask & ~visited
            visited |= frontier
            dist += 1
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    names = os.listdir("/input") if os.path.isdir("/input") else []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
