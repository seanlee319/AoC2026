import sys
from pathlib import Path
from collections import Counter

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()


def part1():
    sum = 0
    distance = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    lines[0] = "r" + lines[0]
    for i in range(1, len(lines[0])):
        if lines[0][i] == lines[0][i - 1]:
            sum += 6
        elif distance[lines[0][i]] > distance[lines[0][i - 1]]:
            sum += distance[lines[0][i]] - distance[lines[0][i - 1]]
        else:
            sum += 6 - (distance[lines[0][i - 1]] - distance[lines[0][i]])

    return sum


def part2():
    #rvbgyo, but b doesn't exist in the input, so rvgyo
    #r to r = 6, r to v = 5, v to g = 4, g to y = 5, y to o = 5, add to 25
    counter = Counter(lines[0])
    print(counter)
    longest = 0
    times6 = sum(counter.values())
    print(times6)
    longest += times6 * 6
    longest -= len(counter) * 6
    #1 extra r was added in part1, so no need to add 6 again, 25 - 6 = 19
    longest += 19


    return longest


print("Part 1:", part1())
print("Part 2:", part2())
