import sys
import heapq
from pathlib import Path
from collections import defaultdict
from math import prod


# Fill in from the puzzle's worked example once you have them.
EXAMPLE_EXPECTED = {"part1": 186276, "part2": 193050}

def convert_to_number_list(lines):
    return [int(num) for num in lines]

def part1(lines):
    ids = convert_to_number_list(lines)
    id_to_count = defaultdict(int)
    for id in ids:
        id_to_count[id] += 1
    top_three_ids = heapq.nlargest(3, id_to_count, key=id_to_count.get)
    return prod(top_three_ids)

def part2(lines):
    ids = convert_to_number_list(lines)
    id_to_count = defaultdict(int)
    for id in ids:
        id_to_count[id] += 1
    bottom_three_ids = heapq.nsmallest(3, id_to_count, key=id_to_count.get)
    return prod(bottom_three_ids)


def main():
    default = Path(__file__).parent / "input.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    lines = path.read_text().splitlines()

    p1, p2 = part1(lines), part2(lines)
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")

    if path.name == "example.in":
        for name, got in (("part1", p1), ("part2", p2)):
            want = EXAMPLE_EXPECTED[name]
            if want is not None:
                status = "OK" if got == want else f"MISMATCH (expected {want})"
                print(f"Example {name}: {status}")


if __name__ == "__main__":
    main()
