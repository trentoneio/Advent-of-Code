#!/usr/bin/env python3

# Part 1: find the shortest repeating instruction pattern that could produce
# each barcode independently. Each character in the repeated pattern is
# checked against every matching position in the barcode. Known characters
# that conflict invalidate a pattern length, while '?' characters are wildcards
# and impose no restriction.

#Init
fn = "/grmn/prj/aoem/garmin/misc/funbox/Advent-of-Code/2026/day4/input-ex"
instrucitonOptions = ['r','o','y','g','b','v']
barcodeList = []

def read_barcodes(fn):
    with open(fn, "r", encoding="utf-8") as file:
            for line in file:
                barcodeList.append(line.strip())

def handle_barcode(barcode):
    # Try every possible pattern length, from shortest to longest.
    pass
    for length in range(1, len(barcode) + 1):
        # pattern[position] stores the known instruction required at that
        # position in the repeating pattern.
        pattern = [None] * length
        validPattern = True

        for i in range(len(barcode)):
            instruction = barcode[i]
            # '?' is illegible, so it does not impose a pattern constraint.
            if instruction == '?':
                continue

            # i % length maps an absolute barcode index to the corresponding slot
            # in one cycle of the repeating pattern. For example, if length is 3,
            # barcode indices 0, 3, 6, and 9 all map to pattern index 0. Indices
            # 1, 4, 7, and 10 map to pattern index 1, and indices 2, 5, 8, and 11
            # map to pattern index 2. The remainder operation therefore identifies
            # the characters that must occupy the same pattern slot. If a slot
            # receives two different known colors, that length cannot repeat.
            position = i % length
            # If this position has already been assigned another known color,
            # the current pattern length cannot produce the barcode.
            if pattern[position] is not None and pattern[position] != instruction:
                validPattern = False
                break

            pattern[position] = instruction

        if validPattern:
            print(f"Pattern found! Barcode: {barcode} -> Pattern: {''.join(p or '_' for p in pattern)}. Length: {length}")
            return length

    return 0


read_barcodes(fn)

# Sum the shortest pattern length found for every barcode.
part1Total = 0
for barcode in barcodeList:
    part1Total += handle_barcode(barcode)

print(f"Part 1: {part1Total}")
