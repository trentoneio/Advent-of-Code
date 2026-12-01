#!/usr/bin/env python3

# Init
input = []
OccurrenceDict = {}

# Populate array
with open("IDs", "r", encoding="utf-8") as file:
    for line in file:
        input.append(int(line.strip()))

# Find all unique items in array, sorted
inputSet = sorted(set(input))

# Check for occurrences and add to dict
for ID in inputSet:
    OccurrenceDict[ID] = input.count(ID)

# Sort dict by value
sortedOccurrenceDict = sorted(OccurrenceDict.items(), key=lambda item: item[1], reverse = True)

# Check (and output) top 3
print("Top 3:")
for key, value in sortedOccurrenceDict[:3]:
    print(f"{key}: {value}")

# Check (and output) bottom 3
print("Bottom 3:")
for key, value in sortedOccurrenceDict[-3:]:
    print(f"{key}: {value}")

# Multiply Top 3
first_three_keys = [item[0] for item in sortedOccurrenceDict[:3]]
output_top = first_three_keys[0] * first_three_keys[1] * first_three_keys[2]
print(f"output_top: {output_top}")

# Multiply Bottom 3
last_three_keys = [item[0] for item in sortedOccurrenceDict[-3:]]
output_bottom = last_three_keys[0] * last_three_keys[1] * last_three_keys[2]
print(f"output_bottom: {output_bottom}")
