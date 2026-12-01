import csv

# Create a dict to keep track of unique IDs
unique_ids = {}

# Load the input
with open('inputs/puzzle.csv', newline='') as csvfile:
  csvreader = csv.reader(csvfile)
  for row in csvreader:
    # Count the instances of each ID
    if row[0] in unique_ids:
      unique_ids[row[0]] += 1
    else:
      unique_ids[row[0]] = 1

# Sort dict by amount of unique instances (low to high)
unique_ids_sorted = dict(sorted(unique_ids.items(), key=lambda item: item[1], reverse=False))

# Get the keys of the sorted object
keys = list(unique_ids_sorted.keys())

# Multiply the 3 least common ones (first 3)
multiplication = int(keys[0]) * int(keys[1]) * int(keys[2])

# Print the solution
print(multiplication)