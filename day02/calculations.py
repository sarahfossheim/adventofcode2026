def calculate_distance(sequence, program):
  sequence_length = len(sequence)
  current_position = 0
  total_distance = 0

  # Loop through the instructions in the program
  for instruction in program:
    distance = 0
    next_position = sequence.index(instruction)

    # Calculate distance (part of same sequence or jump to next one)
    if next_position > current_position:
      distance = next_position - current_position
    else: 
      distance_to_end = sequence_length - current_position
      distance = distance_to_end + next_position

    # Update total distance and current position
    total_distance += distance
    current_position = next_position

  # Return the total distance
  return total_distance
