import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()


def part1():
    return None


def part2():
    return None


print("Part 1:", part1())
print("Part 2:", part2())
