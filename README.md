# Advent of Code 2026

My solutions to 2026's Advent of Code challenge, in Python.

## Layout

```
day1/
  main.py        # part1 / part2 solutions and the runner
  example.in     # worked example from the puzzle text (committed)
  input.txt      # personal puzzle input (git-ignored, never committed)
day2/
  main.py
  example1.in    # one file per example in the puzzle, if there are several
  example2.in
  example3.in
  input.txt
```

## Running

From a day's folder:

```
python3 main.py                 # run on input.txt
python3 main.py example2.in     # run on one file
python3 main.py example         # run every example*.in file
```

`EXAMPLE_EXPECTED` in each `main.py` holds the answers from the puzzle text. When an example
file runs, each part is checked against it and reported as OK or MISMATCH.

## Methodology

1. **Solve first.** Read the puzzle and make a working solution by myself.
2. **Then review.** Bring the working solution back and ask AI for feedback on complexity,
   readability, and idiomatic Python. Make changes based on the review.
3. **Keep the setup consistent.** Each day starts from the same `main.py` template, and
   the personal test `input.txt` is never committed.
