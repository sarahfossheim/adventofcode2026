# Define the color sequence
sequence = list('roygbv')
sequence_length = len(sequence)

# Keep track of position and distance
current_position = 0
total_distance = 0

# Load the input
with open('inputs/puzzle.txt', 'r', encoding='utf-8') as file:
  program_list = list(file.read())

# Loop through all of the instructions
for instruction in program_list:
  distance = 0
  next_position = sequence.index(instruction)

  # Calculate distance (part of same sequence or jump to next one)
  if next_position > current_position:
    distance = next_position - current_position
  else: 
    distance_to_end = sequence_length - current_position
    distance = distance_to_end + next_position

  # Update total distance
  total_distance += distance

  # Update the current position
  current_position = next_position

# SOLUTION
print('part 1:', total_distance)