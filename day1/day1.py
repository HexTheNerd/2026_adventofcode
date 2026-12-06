# identify the 3 most common ids

# make dict, for items in input, 
# if item not in dict, add it
# if item is in dict, increment it

# then multipy the 3 most common id values for answer
import os

ids = {} # global for the dictionary

# open the file
with open("day1\day1input.txt", 'r') as f:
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

# find three highest value keys
#sortedIds = sorted(ids, key=ids.get)
sortedIds = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=False)} # reverse is part 1
print(sortedIds)

keys = list(sortedIds.keys())

answer = int(keys[0]) *  int(keys[1]) *  int(keys[2])
print(answer)