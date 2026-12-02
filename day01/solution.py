import sys
from pathlib import Path
from collections import Counter
import math

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "example"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()

count = Counter(lines)
#print(count)


def part1():
    top3 = [int(count.most_common(3)[i][0]) for i in range(3)]

    print("top 3 nums :", top3)
    
    return math.prod(top3)


def part2():
    least3 = [int(count.most_common()[-i-1][0]) for i in range(3)]

    print("least 3 nums:", least3)

    return math.prod(least3)


print("Part 1:", part1())
print("Part 2:", part2())
