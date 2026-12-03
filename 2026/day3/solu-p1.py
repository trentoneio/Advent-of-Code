#!/usr/bin/env python3


fn = "input"

#init
treeMap= []

def find_squares(map):

    all_squares = []


    # Squares have equidistant corners
    # So, if you have a tree at (x,y) and another at (x+2,y), then to make a square you'd also be
    # looking for trees at (x,y+/-2) and (x+2,y+/-2) to complete the squre.

    for y in range(len(map)):
        row_corners = []
        for x in range(len(map[1])):
            if map[y][x] == '#':
                corner2 = (x,y)
                for corner1 in row_corners:
                    above_square_coordinates, below_square_coordinates = check_square(corner1,corner2)
                    if above_square_coordinates:
                        check_if_square_repeated(all_squares, above_square_coordinates)
                    if below_square_coordinates:
                        check_if_square_repeated(all_squares, below_square_coordinates)
                row_corners.append(corner2)

    return all_squares


def check_if_square_repeated(master_square_list, new_coords):
    if any(set(square) == set(new_coords) for square in master_square_list):
        return 1
    master_square_list.append(new_coords)
    print(f"NEW square found")

def check_square(corner1, corner2):
    above_square_coordinates = None
    below_square_coordinates = None
    # Find distance between corners
    sideLength = corner2[0] - corner1[0]

    # Check if there are trees above/below the corners at the relevant side length
    # Check for upper side:
    # Check for tree above corner 1
    try:
        if corner1[1] - sideLength >= 0 and treeMap[corner1[1] - sideLength][corner1[0]] == '#':
            # If tree found, check for tree above corner 2
            if treeMap[corner2[1] - sideLength][corner2[0]] and treeMap[corner2[1] - sideLength][corner2[0]] == '#':
                print(f"Square found above this line with side length {sideLength}")
                above_square_coordinates = [corner1,corner2,(corner1[0], corner1[1] - sideLength),(corner2[0], corner2[1] - sideLength)]
    except IndexError:
        pass
    # Check for lower side:
    # Check for tree below corner 1
    try:
        if corner1[1] + sideLength < len(treeMap) and treeMap[corner1[1] + sideLength][corner1[0]] == '#':
            # If tree found, check for tree below corner 2
            if treeMap[corner2[1] + sideLength][corner2[0]] and treeMap[corner2[1] + sideLength][corner2[0]] == '#':
                print(f"Square found below this line with side length {sideLength}")
                below_square_coordinates = [corner1,corner2,(corner1[0], corner1[1] + sideLength),(corner2[0], corner2[1] + sideLength)]
    except IndexError:
        pass

    return(above_square_coordinates, below_square_coordinates)

def create_map(fn):
    with open(fn, "r", encoding="utf-8") as file:
        for line in file:
            treeMap.append(list(line.strip()))



create_map(fn)
squares = find_squares(treeMap)
print(f"{len(squares)} squares found")
