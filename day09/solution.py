import sys

# python dayXX/solution.py         -> reads input.txt
from pathlib import Path
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"


def part1():
    lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()
    count = 0

    changed = True
    while changed:
        changed = False
        fixed = []
        for line in lines:
                fixed.append(list(line))
        for i in range(len(lines)):
            for j in range(len(lines[i])):
                unknown = lines[i][j] == "."

                noTop = i == 0 or lines[i-1][j] == "#" or lines[i-1][j] == "L" or lines[i-1][j] == "J" or lines[i-1][j] == "-"
                noLeft = j == 0 or lines[i][j-1] == "#" or lines[i][j-1] == "7" or lines[i][j-1] == "J" or lines[i][j-1] == "|"
                noBot = i == len(lines) - 1 or lines[i+1][j] == "#" or lines[i+1][j] == "F" or lines[i+1][j] == "7" or lines[i+1][j] == "-"
                noRight = j == len(lines[i]) - 1 or lines[i][j+1] == "#" or lines[i][j+1] == "F" or lines[i][j+1] == "L" or lines[i][j+1] == "|"

                mustTop = i != 0 and (lines[i-1][j] == "F" or lines[i-1][j] == "7" or lines[i-1][j] == "|")
                mustLeft = j != 0 and (lines[i][j-1] == "F" or lines[i][j-1] == "L" or lines[i][j-1] == "-")
                mustBot = i != len(lines) - 1 and (lines[i+1][j] == "L" or lines[i+1][j] == "J" or lines[i+1][j] == "|")
                mustRight = j != len(lines[i]) - 1 and (lines[i][j+1] == "7" or lines[i][j+1] == "J" or lines[i][j+1] == "-")

                new = None
                if noTop and noLeft:
                    new = "F"
                elif noTop and noRight:
                    new = "7"
                elif noBot and noLeft:
                    new = "L"
                elif noBot and noRight:
                    new = "J"
                elif noRight and noLeft:
                    new = "|"
                elif noTop and noBot:
                    new = "-"
                elif mustLeft and mustRight:
                    new = "-"
                elif mustTop and mustBot:
                    new = "|"
                elif mustBot and mustRight:
                    new = "F"
                elif mustBot and mustLeft:
                    new = "7"
                elif mustTop and mustRight:
                    new = "L"
                elif mustTop and mustLeft:
                    new = "J"

                if unknown and new is not None:
                    fixed[i][j] = new
                    changed = True
        lines = fixed
        count += 1
    for line in fixed:
        print(line)

    dictPrintTime = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    time = 0
    for i in range(len(fixed)):
        for j in range(len(fixed[i])):
            if fixed[i][j] in dictPrintTime:
                time += (1 + i + 1000 * j) * dictPrintTime[fixed[i][j]]

    return time


def part2():
    return None


print("Part 1:", part1())
print("Part 2:", part2())
