from sys import stdin

# Link to Day
# 

def part_1() -> int:
    #f = open("day2\\day2test.txt", 'r') #  different test input file

    # open the input file
    f = open("day3\\day3input.txt", 'r')
    # spit file into lines
    inputstring = f.read()
    # close the file 
    f.close()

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