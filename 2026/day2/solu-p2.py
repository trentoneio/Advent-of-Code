#!/usr/bin/env python3

# Init
pattern = "roygbv"
patternIdx = 0
# instruction = "rybryb"
# instruction = "vrvbvg"
# instruction = "groovyyoyo"
# instruction = "roygbvroygbvroygbv"
revisedInstruction = ""
occurrenceDict = {}


with open("input", "r", encoding="utf-8") as file:
    for line in file:
        instruction = line


# part two - organize instruction for longest possible distance

# get tally of number of times you can use each instruction
uniqueInstructions = set(instruction)
for value in uniqueInstructions:
    occurrenceDict[value] = instruction.count(value)

# start creating revised instruction

# You can assume that you are "on" whatever instruction was at the last instruction index.
# So, if your instruction is "roy" and while calculating distance you just found the distance
# to 'o', you can assume that you are currently on an 'o'. Therefore, the furthest instruction.
# would be the distance to the next 'o'.

# Just assume your starting position is on a 'r'.
currentPosition = 'r'

for i in range(len(instruction)):
    # Create order of furthest distance to shortest distance to next.
    # This can be algorithmically calculated, but why would I do that? This is AoC, the goal
    # is completion speed
    # Ex: 'r' -> [r, v, b, g, y, o]
    # Ex: 'o' -> orvbgy
    # Actually, it's just the pattern backwards, starting at whatever position you are at.
    # reverse the string
    reversedPattern = pattern[::-1]
    # Find index of current position
    idx = reversedPattern.index(currentPosition)

    # Move everything before the index to the end
    priorityList = reversedPattern[idx:] + reversedPattern[:idx]

    # Select what the next instruction should be
    for key in priorityList:
        if key in occurrenceDict and occurrenceDict[key] != 0:
            # Decrement number of times you can still use this object and append to new instruction
            occurrenceDict[key] = occurrenceDict[key] - 1
            revisedInstruction += key

            # Current position is now whatever what was selected

            currentPosition = key
            break

print(f"revised instruction: {revisedInstruction}")




# part one - Calculate Distance (solu-p1.py logic)

# Loop to find next revisedInstruction
for i in range(len(revisedInstruction)):
    # reset flag to "unfound"
    found = 0

    # set what we are looking for
    looking_for = revisedInstruction[i]

    # if you are sitting on the revisedInstruction at this point, it doesn't count.
    # logically, you can just start from the "next index" to make this work
    patternIdx += 1

    # avoid seg fault
    if (patternIdx) >= (len(pattern) - 1):
        pattern += "roygbv"

    # searching logic
    while found != 1:

        # you found it!
        if pattern[patternIdx] == looking_for:
            found = 1
            print(f"{looking_for} found at idx {patternIdx}")
            continue

        # you missed it, keep searching
        patternIdx += 1

        # avoid seg fault
        if (patternIdx) >= (len(pattern) - 1):
            pattern += "roygbv"

print(f"ending distance {patternIdx}")
