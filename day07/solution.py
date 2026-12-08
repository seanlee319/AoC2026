import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()

dictLocation = dict()

def part1():
    listBetween = []
    listPM = []
    # Parse only: "at" lines go straight into the dict, everything else
    # gets queued and is solved inside the while loop below.
    for line in lines:
        line = line.split()
        print(line)
        if line[2] == "at":
            # print(line[0], line[3])
            numbers = line[3].split(",")
            coords = (int(numbers[0]), int(numbers[1]))
            dictLocation[line[0]] = coords
            # print(dictLocation[line[0]])
        elif line[2] == "between":
            listBetween.append([line[0], line[3], line[5]])
        else:
            calc = line[2].split(",")
            listPM.append([line[0], int(calc[0]), int(calc[1]), line[-1]])
    # print(dictLocation)
    # print(listBetween)
    # print(listPM)
    # print(len(lines))
    print(len(dictLocation), len(listBetween), len(listPM))
    while "X" not in dictLocation:
        tempListBet = []
        tempListPM = []
        for comb in listBetween:
            if comb[1] in dictLocation and comb[2] in dictLocation:
                # print("between")
                xval = (dictLocation[comb[1]][0] + dictLocation[comb[2]][0]) / 2
                yval = (dictLocation[comb[1]][1] + dictLocation[comb[2]][1]) / 2
                dictLocation[comb[0]] = (xval, yval)
            elif comb[0] in dictLocation and comb[1] in dictLocation:
                xval = dictLocation[comb[0]][0] + (dictLocation[comb[0]][0] - dictLocation[comb[1]][0])
                yval = dictLocation[comb[0]][1] + (dictLocation[comb[0]][1] - dictLocation[comb[1]][1])
                dictLocation[comb[2]] = (xval, yval)
            elif comb[0] in dictLocation and comb[2] in dictLocation:
                xval = dictLocation[comb[0]][0] + (dictLocation[comb[0]][0] - dictLocation[comb[2]][0])
                yval = dictLocation[comb[0]][1] + (dictLocation[comb[0]][1] - dictLocation[comb[2]][1])
                dictLocation[comb[1]] = (xval, yval)                
            else:
                tempListBet.append(comb)
        listBetween = tempListBet
        for comb in listPM:
            if comb[3] in dictLocation:
                # print("PM")
                xval = dictLocation[comb[3]][0] + comb[1]
                yval = dictLocation[comb[3]][1] + comb[2]
                dictLocation[comb[0]] = (xval, yval)
            elif comb[0] in dictLocation:
                xval = dictLocation[comb[0]][0] - comb[1]
                yval = dictLocation[comb[0]][1] - comb[2]
                dictLocation[comb[3]] = (xval, yval)                
            else:
                tempListPM.append(comb)
        listPM = tempListPM
        print(len(dictLocation), len(listBetween), len(listPM))
    print(listPM)
    return dictLocation["SHOVEL"]
                
        



def part2():
    print(dictLocation["X"])
    return None


print("Part 1:", part1())
print("Part 2:", part2())
