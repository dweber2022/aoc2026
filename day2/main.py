import sys
from pathlib import Path
from itertools import pairwise

# Expected answers for each example file. Fill in from the puzzle.
EXAMPLE_EXPECTED = {
    "example1.in": {"part1": 11, "part2": None},
    "example2.in": {"part1": 30, "part2": None},
    "example3.in": {"part1": 35, "part2": None},
}


def part1(lines):
    ORDER = "roygbv"

    def get_distance(a, b):
        return (ORDER.index(b) - ORDER.index(a) - 1) % 6 + 1

    program = "r" + lines[0]
    return sum(get_distance(a, b) for (a, b) in pairwise(program))

def part2(lines):
    ...


def run(path):
    lines = path.read_text().splitlines()

    p1, p2 = part1(lines), part2(lines)
    print(f"{path.name} Part 1: {p1}")
    print(f"{path.name} Part 2: {p2}")

    if path.name in EXAMPLE_EXPECTED:
        expected = EXAMPLE_EXPECTED[path.name]
        for name, got in (("part1", p1), ("part2", p2)):
            want = expected[name]
            if want is not None:
                status = "OK" if got == want else f"MISMATCH (expected {want})"
                print(f"  {name}: {status}")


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
