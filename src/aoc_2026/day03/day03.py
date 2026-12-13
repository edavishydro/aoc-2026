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

print(lines)

# first_tree_index = lines[0].find("#")

tree_locations = list()

for line in lines:
    trees_in_line = [i for i, char in enumerate(line) if char == "#"]
    tree_locations.append(trees_in_line)

print(f"tree locations: {tree_locations}\n")

squares = 0
total_rows = len(tree_locations)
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
                if d + row_number >= total_rows:
                    # it's possible to run out of vertical search space
                    continue
                if tree in tree_locations[d + row_number]:
                    print(f"tree found in same column, {d} rows down")
                    if d + tree in tree_locations[d + row_number]:
                        # this checks if tree index plus horizontal delta lives at
                        # the current row number plus the horizontal delta
                        squares += 1
                        print("We've got a square!")
                        print(f"tree: {tree}, row number: {row_number}, delta: {d}")
                        print(
                            f"DeltaV = {d + row_number}: {tree_locations[d + row_number]}"
                        )

    else:
        print(f"No trees in row: {row}")

print(f"Total squares: {squares}")
