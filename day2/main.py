import sys
from pathlib import Path
from itertools import pairwise
from collections import Counter

# Which parts each example file applies to, and its expected answer.
#   "part1": 11    -> run part 1 and check it against 11
#   "part1": None  -> run part 1, no expected answer yet
#   key missing    -> skip that part for this file (e.g. a part-2-only example)
# Files not listed here (like input.txt) run all parts with no checking.
EXAMPLE_EXPECTED = {
    "example1.in": {"part1": 11},
    "example2.in": {"part1": 30},
    "example3.in": {"part1": 35},
    "example4.in": {"part2": 32},
    "example5.in": {"part2": 33},
    "example6.in": {"part2": 55},
    "example7.in": {"part2": 103}
}

ORDER = "roygbv"

def get_distance(a, b):
    return (ORDER.index(b) - ORDER.index(a) - 1) % 6 + 1

def part1(lines):
    program = "r" + lines[0]
    return sum(get_distance(a, b) for (a, b) in pairwise(program))

def get_best_order(program):
        waypoints = set(program) - {'r'}
        best_order = 'r' + ''.join(sorted(waypoints, key=lambda x: -ORDER.index(x)))
        return best_order

def part2(lines):
    program = lines[0]
    counts = Counter(program)
    counts['r'] += 1
    best_order = get_best_order(program)
    max_distance = sum((counts[c] -1) * 6 for c in counts) + sum(get_distance(a, b) for (a, b) in pairwise(best_order))
    return max_distance


def run(path):
    lines = path.read_text().splitlines()
    expected = EXAMPLE_EXPECTED.get(path.name)  # None for input.txt and unlisted files

    for name, solve in (("part1", part1), ("part2", part2)):
        if expected is not None and name not in expected:
            continue  # this example doesn't cover this part
        got = solve(lines)
        want = expected.get(name) if expected is not None else None
        if want is None:
            print(f"{path.name} {name}: {got}")
        else:
            status = "OK" if got == want else f"MISMATCH (expected {want})"
            print(f"{path.name} {name}: {got} [{status}]")


def main():
    here = Path(__file__).parent
    if len(sys.argv) < 2:
        run(here / "input.txt")
        return

    arg = sys.argv[1]
    if Path(arg).is_file():
        run(Path(arg))
    else:
        # A prefix like "example" runs every matching file, e.g. example1.in, example2.in, ...
        for path in sorted(here.glob(f"{arg}*.in")):
            run(path)


if __name__ == "__main__":
    main()
