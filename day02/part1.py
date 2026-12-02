from calculations import calculate_distance

# Define the color sequence
sequence = list('roygbv')

# Load the input
with open('inputs/puzzle.txt', 'r', encoding='utf-8') as file:
  program_list = list(file.read())

# Loop through all of the instructions
total_distance = calculate_distance(sequence, program_list)

# SOLUTION
print('part 1:', total_distance)