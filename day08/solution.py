import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()

seed = lines[0].split()[1]
# print(seed)

password = seed

length = int(lines[1].split()[2])
# print(length)

target = int(lines[2].split()[2])
# print(target)

counter = 1

#Pretty sure 100 loops is well over the target
#Chagned to 1000 to see the pattern
for i in range(1000):
    temp = password[i:i + counter][::-1]
    password += temp
    counter += 1

# print(password)

def part1():
    return password[length-1:length-1+target]


def part2():
    #Does the pattern of adding chars repeat?
    # for i in range(len(password)):
    #     # print(password[:i], password[i:2*i])
    #     if password[:i] == password[i:2*i]:
    #         print(i)
    #It doesn't repeat

    #Does the 8 chars ever repeat?
    dictPass = dict()
    for i in range(len(password) - target + 1):
        if password[i:i+target] in dictPass:
            dictPass[password[i:i+target]].append(i)
        else:
            dictPass[password[i:i+target]] = [i]
    print(len(dictPass))
    dictFreq = dict()
    #It does repeat, but I can't find the pattern. I give up

    #I tried the top 5 most frequently appeared 16 char, but was unsuccessful
    for pw in dictPass:
        dictFreq[pw] = len(dictPass[pw])

    print(dict(sorted(dictFreq.items(), key=lambda item: item[1], reverse=True)[4:5]))


    return None


print("Part 1:", part1())
print("Part 2:", part2())
