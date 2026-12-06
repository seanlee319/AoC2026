import sys
from pathlib import Path

# python dayXX/solution.py         -> reads input.txt
# python dayXX/solution.py example -> reads example.txt
name = sys.argv[1] if len(sys.argv) > 1 else "input"
lines = (Path(__file__).parent / f"{name}.txt").read_text().rstrip("\n").splitlines()


def part1():
    #Elimination: get rid of edges
    listEdges = []
    dictLights = dict()
    for line in lines:
        line = line.split("-")
        light = line[0]
        connections = line[1].split(",")
        # print(light, connections)
        if light not in dictLights:
            dictLights[light] = connections
        else:
            for connection in connections:
                dictLights[light].append(connection)
        for connection in connections:
            if connection not in dictLights:
                dictLights[connection] = [light]
            else:
                dictLights[connection].append(light)
    # print(dictLights)
    print(len(dictLights))
    for light in dictLights:
        # print(light, len(dictLights[light]))
        if len(dictLights[light]) < 4:
            listEdges.append(light)
    # print(listEdges)
    for edge in listEdges:
        del dictLights[edge]
    print(len(dictLights))
    #any light connected to the edge is now the new edge.
    while(len(dictLights)) > 1:
        newEdge = []
        for light in dictLights:
            for i in range(len(dictLights[light])):
                if dictLights[light][i] in listEdges:
                    newEdge.append(light)
        listEdges = newEdge
        for edge in listEdges:
                if edge in dictLights:
                    del dictLights[edge]
        print(len(dictLights))
    print(dictLights)

    return  list(dictLights)[0]

def part2():
    dictLights = dict()
    for line in lines:
        line = line.split("-")
        light = line[0]
        connections = line[1].split(",")
        # print(light, connections)
        if light not in dictLights:
            dictLights[light] = connections
        else:
            for connection in connections:
                dictLights[light].append(connection)
        for connection in connections:
            if connection not in dictLights:
                dictLights[connection] = [light]
            else:
                dictLights[connection].append(light)
    #Fill out the whole gird
    grid = [[0 for _ in range(41)] for _ in range(41)]
    
    #center from part 1
    grid[20][20] = 1552

    print(dictLights['1552'])
    print("283:", dictLights['283'])
    print("276:", dictLights['276'])
    print("1198:", dictLights['1198'])
    print("1624:", dictLights['1624'])
    #if two of the connected lights share 1 same connected light other than 1552, then they are diagonal from each other
    #For example, 
    #283 and 276 both have 1232
    #283 and 1198 share 51
    #276 and 1624 share 1420
    #1624 and 1198 share 203
    #so it would look like this
    #1232 283  51
    #276  1552 1198
    #1420 1624 203
    #However, I don't know how to code this nor a simpler approach, so I give up on part 2 of day 6
    #Anotehr approach i thought of was using dfs to find the distance from ID 1,2, and 3, but again, I don't think I can do much with that information nor do I think that's the correct approach
    for row in grid:
        print(" ".join(str(cell) for cell in row))

    return None


print("Part 1:", part1())
print("Part 2:", part2())
