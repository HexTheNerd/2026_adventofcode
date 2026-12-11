from sys import stdin

# Link to Day
# https://adventofcode.com/2026/day/2

# follow colorful waypoints
# how far will the program take the robot
# red waypoint, o causes a distance of 1
# roygbv repeats, each instruction goes to the next instance of the letter
# roygbvroygbvroygbvroygbvroygbvroygbvroygbv
# robot starts at a red, how far does it go with the input?


# take input string as an iteratable, since its the instructions

def part_1() -> int:
    #f = open("day2\\day2test.txt", 'r')

    # open the input file
    f = open("day2\\day2input.txt", 'r')
    # spit file into lines
    inputstring = f.read()
    # close the file 
    f.close()

    currentChar = 'r'
    totalDistance = 0
    pattern = "roygbv"

    # This is where you parse input
    for char in inputstring:
        # longest step
        if (currentChar == char):
            totalDistance += 6
        else:
            # if after just add distance to end
            if (pattern.find(currentChar) < pattern.find(char)):
                totalDistance += (pattern.find(char)- pattern.find(currentChar)) 
                currentChar = char
            # if before currentChar add distance to end and distance to char
            elif (pattern.find(currentChar) > pattern.find(char)):
                totalDistance += pattern.find(char)  + (6 - pattern.find(currentChar))
                currentChar = char

    # return the answer
    return totalDistance



def part_2() -> int:

    # open the input file
    f = open("day2\\day2input.txt", 'r')
    # spit file into lines
    inputstring = f.read()
    # close the file 
    f.close()

    count = {'r': 0, 'v': 0, 'b': 0, 'g': 0, 'y': 0, 'o': 0}

    # count the total of each command
    for op in inputstring:
        if op in count:
            count.update({op:count[op] + 1})

    output = []

    # make the output list with the counts 
    # sort to rvbgyo
    for key in count:
        for i in range(count[key]):
            output.append(key)

    # ----- Part 1 Code Start ----- # 
    currentChar = 'r'
    totalDistance = 0
    pattern = "roygbv"

     # This is where you parse input
    for char in output:
        # longest step
        if (currentChar == char):
            totalDistance += 6
        else:
            # if after just add distance to end
            if (pattern.find(currentChar) < pattern.find(char)):
                totalDistance += (pattern.find(char)- pattern.find(currentChar)) 
                currentChar = char
            # if before currentChar add distance to end and distance to char
            elif (pattern.find(currentChar) > pattern.find(char)):
                totalDistance += pattern.find(char)  + (6 - pattern.find(currentChar))
                currentChar = char

    # return the answer
    return totalDistance

    # ----- Part 1 Code End ----- # 

# Main for the file
if __name__ == '__main__':

    # Do Part 1 
    print("Part 1 ():", part_1())

    # Do Part 2
    print("Part 2 ():", part_2())