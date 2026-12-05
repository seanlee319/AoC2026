import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()

lines[0] = lines[0].replace("[", "")
lines[0] = lines[0].replace("]", "")
inputs = lines[0].split()


def calc(input):
    num = int(input[0])
    for i in range(1, len(input)):
        # print("num: ", num, input[i])
        if input[i] == "oct":
            num =int(oct(num)[2:])
            # print("oct: ", num)
        elif input[i] == "bksp":
            num = num // 10
            # print("bksp: ", num)
        elif input[i].isdigit():
            num = int(str(num) + str(input[i]))
            # print("isdigit: ", num)
        elif input[i].startswith("*"):
            num *= int(input[i][1])
            # print("*: ", num)
        elif "->" in input[i] and input[i][0] in str(num):
            num = int(str(num).replace(input[i][0], input[i][3]))
            # print("->: ", num)
        elif input[i].startswith("/"):
            num = num // int(input[i][1])
            # print("/: ", num )
    # print(input, num)
    return num

setDistinct = set()

def part1():
    #hardcode inputs[5] because I solved the problem thinking there was only one [A], but [B] is also a possible input
    #0->9 turns the 0 into a 9, making 9 a possible input
    nums = [inputs[0], inputs[5], 9]

    
    twoComb = []
    for num in nums:
        for input in inputs:
            twoComb.append((num,input))
    
    # print(twoComb)
    
    threeComb = []
    
    for combinations in twoComb:
        for input in inputs:
            threeComb.append((*combinations, input))
    # print(threeComb)

    fullComb = twoComb + threeComb

    for combs in fullComb:
        setDistinct.add(calc(combs))

    print(setDistinct)

    return sum(setDistinct)


def part2():
    #I can probably use the set as my first inputs since they have all the numbers + the resulting numbers from up to 3 inputs
    nums = list(setDistinct)

    #I don't know how to get all the combinations, so do it in an infinite loop until the number stops increasing. Ctrl + C after a bit
    #Of course I could have added a counter and stop the loop if the answer didn't change for a certain number, but that's extra code that could be avoided
    while True:
        for num in nums:
                for input in inputs:
                    if calc((num, input)) < 10000:
                        setDistinct.add(calc((num, input)))
                        print(sum(setDistinct))
        nums = list(setDistinct)

    return sum(setDistinct)


print("Part 1:", part1())
print("Part 2:", part2())