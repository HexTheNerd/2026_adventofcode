from sys import stdin

# Link to Day
# https://adventofcode.com/2026/day/3

def part_1() -> int:
    #f = open("day2\\day2test.txt", 'r') #  different test input file

    # open the input file
    f = open("day3\\day3input.txt", 'r')
    # spit file into lines
    inputstring = f.read()
    # close the file 
    f.close()

    print(inputstring)

    # find the total number of times a square occurs
    # use the position of the corner and go down or go to the right
    #   once you get one you have to iterate 

    # This is where you parse input
    pass

def part_2() -> int:
    pass




# Main for the file
if __name__ == '__main__':
    # Do Part 1 
    print("Part 1 ():", part_1())

    # Do Part 2
    print("Part 2 ():", part_2())