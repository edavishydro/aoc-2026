id_counts = {}

with open("input.txt", "r") as f:
    for line in f:
        id = line.strip()
        id_counts[id] = id_counts.get(id, 0) + 1

## Grab top three ids with the highest counts
id_counts_sorted = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)
top_3 = [int(id) for id, counts in id_counts_sorted[:3]]

## Multiply the top three ids together
total = top_3[0] * top_3[1] * top_3[2]
print(f"Top three IDs: {top_3}, Total: {total}")


bottom_three = [int(id) for id, counts in id_counts_sorted[-3:]]
bottom_total = bottom_three[0] * bottom_three[1] * bottom_three[2]
print(f"Bottom three IDs: {bottom_three}, Total: {bottom_total}")
