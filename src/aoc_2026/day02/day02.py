move_pattern = "roygbv"
waypoints = {k: v + 1 for v, k in enumerate(move_pattern)}

with open("input.txt", "r") as f:
    program = f.read().strip()

test_program = "roygbvroygbvroygbv"

## Program moves through the set pattern sequentially
## First move is from 'r'
## A move from 'r' to 'y' is equal to 2 hops
## Movement can only happen in forward direction
## A move from 'y' to 'r' is 4 hops
## A move from 'y' to 'y' is 6 hops
## Need to calculate the total number of hops for the entire program

## If hop doesn't require looping back to start of program, we could add the delta of the indices.
##


def calculate_hops(program: list[str]) -> int:
    print(f"Program: {program}")
    waypoint_indices = [waypoints[loc] for loc in program]

    deltas = [0] * len(program)
    for i in range(len(waypoint_indices)):
        if i == 0:
            previous_value = 1
        else:
            previous_value = waypoint_indices[i - 1]

        delta = waypoint_indices[i] - previous_value

        deltas[i] = delta

    hops_sequence = [v + 6 if v < 1 else v for v in deltas]

    total_hops = sum(hops_sequence)

    return total_hops


def maximize_hops(program: list[str]) -> int:
    print(f"Program: {program}")
    waypoint_indices = [waypoints[loc] for loc in program]

    ## Maximize hops
    ## Strat: get all first index, then last, popping as we go
    original_waypoints = list(waypoints.keys())
    optimal_order = [""] * len(waypoints)
    for i in range(len(original_waypoints)):
        if i > 0:
            val = original_waypoints.pop()
        else:
            val = original_waypoints.pop(0)
        optimal_order[i] = val

    counts = {w: 0 for w in optimal_order}

    for waypoint in optimal_order:
        count = program.count(waypoint)
        counts[waypoint] = count

    print(counts)

    new_program = "".join([k * v for k, v in counts.items()])

    return new_program


# ans = calculate_hops(program)
ans = calculate_hops(maximize_hops(program))
print(ans)
