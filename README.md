# 64-Maze Blitz: Fastest Python Solver Wins

[![Competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Djebrix/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Djebrix/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of grid mazes. For each maze
it writes the fewest 4-directional steps from `S` to `E`, or `-1` when `E`
cannot be reached.

## Method

Breadth-first search from `S`, layer by layer, with early exit the moment
`E` is reached. Three things keep it fast:

- **One byte read.** The whole input file is read as bytes once and split
  with C-level `split`.
- **Wall-padded flat grid.** Each maze is laid out as a flat `bytearray`
  with a one-cell `#` border, so every neighbour lookup is in bounds and
  the hot loop needs no boundary checks.
- **Walls pre-marked visited.** A single C-level `translate` turns walls
  into visited cells, so the inner loop does exactly one `bytearray`
  lookup per neighbour — no separate wall test.

Python 3.13, standard library only, no network. Deterministic: the same
input always produces byte-identical output.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

`INPUT_FILE` / `OUTPUT_FILE` environment variables override the paths.

## License

MIT — see [LICENSE](LICENSE).
