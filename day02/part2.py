from calculations import calculate_distance

# Define the color sequence
sequence = list('roygbv')

# Load the input
with open('inputs/puzzle.txt', 'r', encoding='utf-8') as file:
  program_list = list(file.read())

# Get the desired order to maximise distance ('oygbvr')
sequence_rearranged = sequence[1:] + sequence[:1]

# Rearrange program input based on the desired order
program_rearranged = sorted(program_list, key=sequence_rearranged.index, reverse=True)

# Loop through all of the instructions
total_distance = calculate_distance(sequence, program_rearranged)

# SOLUTION
print('part 2:', total_distance)