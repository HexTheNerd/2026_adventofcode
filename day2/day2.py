from sys import stdin

# Link to Day
# https://adventofcode.com/2026/day/2

def part_1() -> int:
    pass

def part_2() -> int:
    pass

# Main for the file
if __name__ == '__main__':

    # open the input file
    with open("day2\day2input.txt", 'r') as f:
    # spit file into lines
        lines = [line.rstrip() for line in f]

        # iterate through each line
        for items in lines:
            # if not in the dictionary already, add it 
            if (ids.get(items) == None):
                ids[items] = 1
            # if in the dictionary already, iterate
            else:
                ids.update({items:ids[items] + 1})    

    # close the file 
    f.close()


    # This is where you parse input


    # Do Part 1 
    print("Part 1 ():", part_1())

    # Do Part 2
    print("Part 2 ():", part_2())