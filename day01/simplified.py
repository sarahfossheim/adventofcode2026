# Create a list of all IDs
ids = []

# Load the input
with open('inputs/puzzle.txt', 'r', encoding='utf-8') as file:
  ids = file.read().splitlines()

# Sort the IDs by count (high to low)
ids_sorted = sorted(set(ids), key=lambda x: ids.count(x), reverse=True)

# Part 1: Multiply the most common ones (first 3)
solution_part1 = int(ids_sorted[0]) * int(ids_sorted[1]) * int(ids_sorted[2])

# Part 2: Multiply the least common ones (last 3)
solution_part2 = int(ids_sorted[-1]) * int(ids_sorted[-2]) * int(ids_sorted[-3])

print('solution part 1:', solution_part1)
print('solution part 2:', solution_part2)