#!/usr/bin/env python3

# Init
pattern = "roygbv"
patternIdx = 0
# instruction = "obbvb"
# instruction = "roygbv"
# instruction = "vbgyor"
# instruction = "vvvvvv"

with open("input", "r", encoding="utf-8") as file:
    for line in file:
        instruction = line


# Loop to find next instruction
for i in range(len(instruction)):
    # reset flag to "unfound"
    found = 0

    # set what we are looking for
    looking_for = instruction[i]

    # if you are sitting on the instruction at this point, it doesn't count.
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
