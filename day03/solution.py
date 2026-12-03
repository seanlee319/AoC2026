import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()


def part1():
    squares = 0
    for r in range(len(lines) - 1):
        for c in range(len(lines[r]) - 1):
            if lines[r][c] == "#":
                for i in range(1,min(len(lines[r])- c, len(lines) - r)):
                    if lines[r + i][c + i] == "#" and lines[r + i][c] == "#" and lines[r][c + i] == "#":
                        squares += 1
                        print(r,c,i)
    return squares


def part2():
    squares = 0
    #from part 1
    for r in range(len(lines) - 1):
        for c in range(len(lines[r]) - 1):
            if lines[r][c] == "#":
                for i in range(1,min(len(lines[r])- c, len(lines) - r)):
                    if lines[r + i][c + i] == "#" and lines[r + i][c] == "#" and lines[r][c + i] == "#":
                        squares += 1
                        print(r,c,i)
    #roated squares caluclation
    for r in range(len(lines) - 1):
        for c in range(len(lines[r]) - 1):
            if lines[r][c] == "#":
                for i in range(1,max(len(lines[r])- c, len(lines) - r)):    
                    for j in range (1, max(len(lines[r]) - c, len(lines) - r)):
                        if r + i + j < len(lines) and c - i + j >= 0 and c + j < len(lines[r]) and r + j < len(lines) and r + i < len(lines) and c - i >= 0:
                            if lines[r + i][c + j] == "#" and lines[r + j][c - i] == "#" and lines[r + i + j][c - i + j] == "#":
                                squares += 1
                                print(r,c,i,j)
    return squares

print("Part 1:", part1())
print("Part 2:", part2())
