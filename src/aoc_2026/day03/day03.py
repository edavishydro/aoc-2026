## Read file in

# "#" is a tree, "." is ground.
# A square is a group of 4 trees that have identical non-diagonal distances from one another
# Scan each line, grab index of each tree.


with open("input.txt", "r") as f:
    lines = [line.rstrip("\n") for line in f]

# test_squares = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""
# test_squares = """#...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#"""
# test_squares = """#.#.#
# .....
# #.#.#
# .....
# #.#.#"""
# test_squares = """#####
# #####
# #####
# #####
# #####"""
# lines = test_squares.splitlines()


# first_tree_index = lines[0].find("#")

map_height = len(lines)
map_width = len(lines[0])

tree_locations = list()

for line in lines:
    trees_in_line = [i for i, char in enumerate(line) if char == "#"]
    tree_locations.append(trees_in_line)

# print(f"tree locations: {tree_locations}\n")


def count_tree_squares(tree_locations):
    squares = 0
    for row_number, row in enumerate(tree_locations):
        # Start with first row, get horiz deltas
        # For each delta, advance that many rows down to see if tree index exists
        # If yes, see if it has identical delta in row
        # If yes, square. If no, move on.
        if row != []:
            for column, tree in enumerate(row):
                deltas = [value - tree for value in row[column:]]
                # this is the distance between trees in the same row

                for d in deltas[1:]:
                    # the first delta is always 0, so skip that one
                    if d + row_number >= map_height:
                        # it's possible to run out of vertical search space
                        continue
                    if tree in tree_locations[d + row_number]:
                        # print(f"tree found in same column, {d} rows down")
                        if d + tree in tree_locations[d + row_number]:
                            # this checks if tree index plus horizontal delta lives at
                            # the current row number plus the horizontal delta
                            squares += 1
                            # print("We've got a square!")
                            # print(f"tree: {tree}, row number: {row_number}, delta: {d}")
                            # print(
                            #     f"DeltaV = {d + row_number}: {tree_locations[d + row_number]}"
                            # )

        else:
            # print(f"No trees in row: {row}")
            pass
    return squares


squares = count_tree_squares(tree_locations)


def count_rotated_squares(tree_locations):
    """
    .#...
    ....#    +3, +1
    .....    N/A
    #....    -1, +3
    ...#.    +4, +2
    """

    # TL: 0,0 (reference)
    # TR: +3x, +1y (from TL)
    # BR: -1x, +3y (from TR)
    # BL: -3x, -1y (from BR)

    """
    ..#..
    .....   N/A
    #...#   +2, +2; -2, +2
    .....   N/A
    ..#..   +0, +4
    """

    # TL: 0,0 (ref)
    # TR: +2x, +2y (from TL)
    # BR: -2x, +2y (from TR)
    # BL: -2x, -2y (from BR)

    # TR = +a_x, +b_y
    # BR = -b_x, +a_y
    # BL = -a_x, -b_y

    squares = 0
    for row_number, row in enumerate(tree_locations):
        # Start with first row, get horiz deltas
        # For each delta, advance that many rows down to see if tree index exists
        # If yes, see if it has identical delta in row
        # If yes, square. If no, move on.
        if row != []:
            for tree in row:
                for a in range(1, map_width - tree):
                    for b in range(map_height - row_number):
                        tr_x = tree + a
                        tr_y = row_number + b

                        br_x = tr_x - b
                        br_y = tr_y + a

                        if br_y > (map_height - 1):
                            continue

                        bl_x = br_x - a
                        bl_y = br_y - b

                        if bl_x < 0:
                            continue

                        if tr_x in tree_locations[tr_y]:
                            if br_x in tree_locations[br_y]:
                                if bl_x in tree_locations[bl_y]:
                                    print(f"TR found: {tr_x, tr_y}")
                                    print(f"BR found: {br_x, br_y}")
                                    print(f"BL found: {bl_x, bl_y}")
                                    squares += 1

    #             for d in deltas[1:]:
    #                 # the first delta is always 0, so skip that one
    #                 if d + row_number >= map_height:
    #                     # it's possible to run out of vertical search space
    #                     continue
    #                 if tree in tree_locations[d + row_number]:
    #                     # print(f"tree found in same column, {d} rows down")
    #                     if d + tree in tree_locations[d + row_number]:
    #                         # this checks if tree index plus horizontal delta lives at
    #                         # the current row number plus the horizontal delta
    #                         squares += 1
    #                         # print("We've got a square!")
    #                         # print(f"tree: {tree}, row number: {row_number}, delta: {d}")
    #                         # print(
    #                         #     f"DeltaV = {d + row_number}: {tree_locations[d + row_number]}"
    #                         # )
    #
    #     else:
    #         # print(f"No trees in row: {row}")
    #         pass
    return squares


rot_squares = count_rotated_squares(tree_locations)

print(f"Total squares: {squares}")
print(f"Total rotated squares: {rot_squares}")
