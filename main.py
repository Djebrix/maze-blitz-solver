"""64-Maze Blitz: fastest exact shortest-path solver.

Reads one batch of mazes from /input/<id>.in (the only file in /input,
or $INPUT_FILE when set) and writes one answer line per maze to
/output/<id>.out (or $OUTPUT_FILE when set).

Method: breadth-first search from 'S', layer by layer. Each maze lives
on a flat grid padded with a one-cell wall border, so neighbours never
need a bounds check. A single C-level translate turns the grid into a
visited map (walls = 2, open = 0), so the hot loop does exactly one
bytearray lookup per neighbour -- no separate wall test.

Early exit costs nothing per cell: instead of comparing every neighbour
against 'E', the four cells next to 'E' are tested once per layer. Any
of them visited means 'E' is one step from the current layer (a visited
'E'-neighbour from an earlier layer would already have ended the
search), so the answer is the layer number.

Standard library only, no network. Deterministic: the same input always
produces byte-identical output.
"""

import os

_WALL = 35  # ord('#')
# bytearray.translate table: '#' -> 2 (wall), anything else -> 0 (open).
_TABLE = bytes(2 if i == _WALL else 0 for i in range(256))


def _input_path():
    p = os.environ.get("INPUT_FILE")
    if p:
        return p
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    return "/input/" + (names[0] if names else os.listdir("/input")[0])


def _output_path(in_path):
    p = os.environ.get("OUTPUT_FILE")
    if p:
        return p
    name = os.path.basename(in_path)
    if name.endswith(".in"):
        name = name[:-3]
    os.makedirs("/output", exist_ok=True)
    return "/output/" + name + ".out"


def _bfs(grid, s, e, w):
    """Shortest S->E steps on the wall-padded flat grid, or -1."""
    seen = grid.translate(_TABLE)
    seen[s] = 1
    a, b, c, d = e - 1, e + 1, e - w, e + w
    frontier = [s]
    dist = 0
    while frontier:
        dist += 1
        if seen[a] == 1 or seen[b] == 1 or seen[c] == 1 or seen[d] == 1:
            return dist
        nxt = []
        ap = nxt.append
        for p in frontier:
            q = p - 1
            if not seen[q]:
                seen[q] = 1
                ap(q)
            q = p + 1
            if not seen[q]:
                seen[q] = 1
                ap(q)
            q = p - w
            if not seen[q]:
                seen[q] = 1
                ap(q)
            q = p + w
            if not seen[q]:
                seen[q] = 1
                ap(q)
        frontier = nxt
    return -1


def main():
    in_path = _input_path()
    with open(in_path, "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        w = c + 2
        grid = bytearray(b"#" * (w * (r + 2)))
        base = w + 1
        for i in range(r):
            row = lines[pos + i]
            grid[base + i * w:base + i * w + c] = row
        pos += r
        s = grid.find(b"S")
        e = grid.find(b"E")
        out.append(str(_bfs(grid, s, e, w)))
    with open(_output_path(in_path), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
