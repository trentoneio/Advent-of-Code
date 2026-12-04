#!/usr/bin/env python3

# Part 2: combine every barcode in the input into one continuous string.
# The printer now receives instructions for this one combined barcode, so
# find the shortest repeating pattern that satisfies all of its known characters.

fn = "/grmn/prj/aoem/garmin/misc/funbox/Advent-of-Code/2026/day4/input-ex"
barcodeList = []


def read_barcodes(fn):
    with open(fn, "r", encoding="utf-8") as file:
        for line in file:
            barcodeList.append(line.strip())


def handle_combined_barcode(barcode):
    # Try every possible pattern length, starting with the cheapest one.
    for length in range(1, len(barcode) + 1):
        # A None in this list means that no known character has fixed this
        # position in the repeating pattern yet.
        pattern = [None] * length
        validPattern = True

        for i in range(len(barcode)):
            instruction = barcode[i]

            # A wildcard is not a conflict and does not constrain a pattern slot.
            if instruction == '?':
                continue

            # The barcode repeats the pattern, so absolute index i maps back
            # into pattern index i % length.
            position = i % length

            # If a pattern slot already requires a different known color, this
            # pattern length cannot reproduce the combined barcode.
            if pattern[position] is not None and pattern[position] != instruction:
                validPattern = False
                break

            pattern[position] = instruction

        if validPattern:
            foundPattern = ''.join(p or '_' for p in pattern)
            print(f"Pattern found: {foundPattern}. Length: {length}")
            return length

    return 0


read_barcodes(fn)

combinedBarcode = ''.join(barcodeList)
part2Total = handle_combined_barcode(combinedBarcode)

print(f"Combined barcode: {combinedBarcode}")
print(f"Part 2: {part2Total}")
