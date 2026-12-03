#!/usr/bin/env python3


fn = "/grmn/prj/aoem/garmin/misc/funbox/Advent-of-Code/2026/day3/input"

#init
treeMap= []

def find_squares(map):

    all_squares = []


    # Rotate each possible side by 90 degrees to find the other two corners.
    corners = [(x, y) for y, row in enumerate(map) for x, cell in enumerate(row) if cell == '#']
    for i, corner1 in enumerate(corners):
        for corner2 in corners[i + 1:]:
            for square in check_square(corner1, corner2):
                check_if_square_repeated(all_squares, square)

    return all_squares


def check_if_square_repeated(master_square_list, new_coords):
    if any(set(square) == set(new_coords) for square in master_square_list):
        return 1
    master_square_list.append(new_coords)
    print(f"NEW square found")

def check_square(corner1, corner2):
    squares = []
    dx = corner2[0] - corner1[0]
    dy = corner2[1] - corner1[1]

    for perpendicular_x, perpendicular_y in ((-dy, dx), (dy, -dx)):
        corner3 = (corner1[0] + perpendicular_x, corner1[1] + perpendicular_y)
        corner4 = (corner2[0] + perpendicular_x, corner2[1] + perpendicular_y)
        if all(
            0 <= y < len(treeMap)
            and 0 <= x < len(treeMap[y])
            and treeMap[y][x] == '#'
            for x, y in (corner3, corner4)
        ):
            squares.append([corner1, corner2, corner3, corner4])

    return squares

def create_map(fn):
    with open(fn, "r", encoding="utf-8") as file:
        for line in file:
            treeMap.append(list(line.strip()))



create_map(fn)
squares = find_squares(treeMap)
print(f"{len(squares)} squares found")
