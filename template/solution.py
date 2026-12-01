import sys
from pathlib import Path

# python dayXX/solution.py         -> part 1 reads input1.txt,   part 2 reads input2.txt
# python dayXX/solution.py example -> part 1 reads example1.txt, part 2 reads example2.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"


def read(part):
    return (Path(__file__).parent / f"{name}{part}.txt").read_text().rstrip("\n")


def part1():
    lines = read(1).splitlines()


def part2():
    lines = read(2).splitlines()


print("Part 1:", part1())
print("Part 2:", part2())
