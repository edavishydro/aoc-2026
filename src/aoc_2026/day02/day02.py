move_pattern = "roygbv"
waypoints = {k: v + 1 for v, k in enumerate(move_pattern)}

with open("input.txt", "r") as f:
    program = f.read().strip()

print(program[:20])

print(waypoints)

## Program moves through the set pattern sequentially
## First move is from 'r'
## A move from 'r' to 'y' is equal to 2 hops
## Movement can only happen in forward direction
## A move from 'y' to 'r' is 4 hops
## A move from 'y' to 'y' is 6 hops
## Need to calculate the total number of hops for the entire program

## If hop doesn't require looping back to start of program, we could add the delta of the indices.
##
