START_POINT = 50

current_point = START_POINT
zero_count = 0

with open('01/input.txt', 'r') as f:
  for line in f:
    # split the instruction into direction and distance
    direction = line[0]
    distance = int(line[1:])

    # If direction is R, we're going towards the higher numbers, so add
    # the distance. If it's L, we're going towards the lower numbers.
    if (direction == 'R'):
      new_point = (current_point + distance) % 100
    else:
      new_point = (current_point - distance) % 100

    # If the new point is exactly zero we want to update the zero count
    if (new_point == 0):
      zero_count += 1

    print(f'current={current_point}, direction={direction}, distance={distance}, new point = {new_point}')
    current_point=new_point

print(f'Zero count is {zero_count}')

# Result: right first time, gold star
