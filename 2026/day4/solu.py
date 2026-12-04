#!/usr/bin/env python3

#Init
fn = "/grmn/prj/aoem/garmin/misc/funbox/Advent-of-Code/2026/day4/input-ex"
instrucitonOptions = ['r','o','y','g','b','v']
barcodeList = []

def read_barcodes(fn):
    with open(fn, "r", encoding="utf-8") as file:
            for line in file:
                barcodeList.append(line.strip())

def handle_barcode(barcode):
    uniqueBarcodeInstructions = set(barcode)
    pattern = ""

    # Special Cases

    # Pattern finding logic is only necessary in the case that a '?' is in the barcode
    if '?' not in uniqueBarcodeInstructions:
        # Pattern is already in string. We just need to find it...
        # Most of this logic is actually unnecessary since all we need is the length of the pattern
        # All we really need to output is the length of uniqueBarcodeInstructions
        pattern = barcode[:len(uniqueBarcodeInstructions)]
        print(f"Pattern found! Barcode: {barcode} -> Pattern: {pattern}. Length: {len(uniqueBarcodeInstructions)}")
        return len(uniqueBarcodeInstructions)

    # I guess we also don't need to find a pattern if there is only a '?' in the barcode
    if '?' in uniqueBarcodeInstructions and len(uniqueBarcodeInstructions) == 1:
        print(f"Barcode only has '?'. Barcode: {barcode} -> Pattern: (doesn't matter). Length: 1")
        return 1

    # If there is only one character that is not "?" then the whole barcode can be filled with that
    if len(uniqueBarcodeInstructions) == 2:
        uniqueBarcodeInstructions.remove('?')
        print(f"Barcode only has one unique char besides '?' and that char is {uniqueBarcodeInstructions}. Length: 1" )
        return 1

    # Ok, now the hard part.

    # So, all of the '?' can be replaced with any character. But realistically, ensure that we are
    # using the least instructions possible, we still want to only use instructions that are in
    # uniqueBarcodeInstructions

    # If the barcode starts with a character that is not '?', then the first character in the
    # pattern must be barcode[0]. Then, we must build a pattern that at lest "hard defines" the
    # first and second character. We can then use the random spots to try to bulid a pattern that
    # will hit other characters
    if barcode[0] != '?':
        for i in range(len(barcode)):
            if len(set(pattern)) < 3:
                pattern += barcode[i]
                continue
            break

    return 0



read_barcodes(fn)
for barcode in barcodeList:
    handle_barcode(barcode)

print("This is how far I made it before my self asserted cutoff time to work on AoC")
