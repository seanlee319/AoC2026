import sys
from pathlib import Path
from collections import Counter

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()

def part1():
    total = 0
    for line in lines:
        for n in range(1, len(line) + 1):
            substrings = [line[i:i + n] for i in range(0, len(line), n)]

            all_columns_ok = True
            for j in range(n):
                colors = set()
                for substring in substrings:
                    if j < len(substring):
                        colors.add(substring[j])

                if len(colors) == 1 or (len(colors) == 2 and "?" in colors):
                    pass
                else:
                    all_columns_ok = False
                    break

            if all_columns_ok:
                total += n
                break

    return total

def part2():
    newString = ""
    ans = 0

    for line in lines:
        newString += line
    for n in range(1, len(newString) + 1):
        substrings = [newString[i:i + n] for i in range(0, len(newString), n)]

        all_columns_ok = True
        for j in range(n):
            colors = set()
            for substring in substrings:
                if j < len(substring):
                    colors.add(substring[j])

            if len(colors) == 1 or (len(colors) == 2 and "?" in colors):
                pass
            else:
                all_columns_ok = False
                break

        if all_columns_ok:
            ans += n
            break
    
    return ans



print("Part 1:", part1())
print("Part 2:", part2())
