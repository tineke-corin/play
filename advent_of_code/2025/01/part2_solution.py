
def get_zeros(start, direction, distance):
  zero_count = 0
  if (direction == 'R'):
    new_point = (start + distance) % 100
    zero_count = (start + distance) // 100
    passed_zero = (start != 0 and new_point < start and zero_count == 0)
  else:
    new_point = (start - distance) % 100
    print(f'start-dist={start - distance}, // 100 = {abs(start-distance)//100}')
    zero_count = abs(start - distance) // 100
    print(f'zero count {zero_count}')
    passed_zero = (start != 0 and start < new_point and zero_count == 0)
    print(f'passed zero {passed_zero}')
  if (passed_zero or (zero_count == 0 and new_point == 0)):
    zero_count += 1
  return new_point, zero_count 

# np, z = get_zeros(50, 'L', 68)
# assert np == 82
# assert z == 1
# np, z = get_zeros(82, 'L', 30)
# assert np == 52, f'{np} should be 52'
# assert z ==0
# np, z = get_zeros(52, 'R', 48)
# assert np == 0
# assert z == 1
# np, z = get_zeros(0, 'L', 5)
# assert np == 95
# assert z == 0
# np, z = get_zeros(0, 'L', 105)
# assert np == 95
# assert z == 1
# np, z = get_zeros(1, 'L', 105)
# assert np == 96
# assert z == 1
# np, z = get_zeros(1, 'L', 305)
# assert np == 96
# assert z == 3
# np, z = get_zeros(95, 'R', 60)
# assert np == 55
# assert z == 1
# np, z = get_zeros(0, 'R', 155)
# assert np == 55
# assert z == 1
# np, z = get_zeros(1, 'R', 155)
# assert np == 56
# assert z == 1
# np, z = get_zeros(1, 'R', 355)
# assert np == 56
# assert z == 3
# np, z = get_zeros(0, '6', 794)
# assert np == 6
# assert z == 7

# From 0 to 10 going L by 990: 9
np, z = get_zeros(0, 'l', 990)
# left by 90 would give 10 with 0 zero passes
# left by 990 will give 10 with 9 zero passes
assert np == 10, f'Expected 10 got {np}'
assert z == 9, f'Expected 9 got {z}'


# From 1 to 11 going L by 990: 10
np, z = get_zeros(1, 'l', 990)
# left by 90 would give 11 with 1 zero pass
# left by 990 will give 11 with 10 zero passes
assert np == 11, f'Expected 11 got {np}'
assert z == 10, f'Expected 10 got {z}'

"""
R32
R2
R4
R1
L28
L35
R16
R43
L24
R24
R35
L9
L47
L7
L21
L8
L25
L17
L21
L45
R24
R25
R20
R48
L4
L17
R12
L29
R19
R17
R35
L35
L41
R14
R20
R14
R37
R29
R29
R14
R48
L14
L46
L3
L23
R45
L36
R14
L40
R4
L96
L4
R91
L78
R87
R30
R60
L75
L15
R15
L15
L30
R39
R52
L26
R84
R81
R17
L17
L49
L47
R96
R87
L87
L57
L61
R13
L53
L11
R5
L36
R86
L51
L35
R62
R38
R43
L3
L65
R41
L14
L2
R10
L38
L72
R28
R65
R17
L3
R36
L743
L17
R93
R479
R203
R1
R1
L13
L47
L343
L65
L18
L74
L7
L93
R966
L38
R724
R81
R23
R12
L30
R92
L65
L70
R80
L78
L59
R49
L35
L341
L72
R61
L68
L96
L36
R3
R697
R17
R2
R66
R15
R24
R76
R903
L2
R990
R88
R521
L708
R8
R61
L33
R95
R90
L13
R42
L535
L45
"""

START_POINT = 50
current_point = START_POINT
zero_count = 0
with open('01/example_input.txt', 'r') as f:
  for line in f:
    # split the instruction into direction and distance
    direction = line[0]
    distance = int(line[1:])
    num_full_rotations = 0
    passed_zero = False

    new_point, zero_passes = get_zeros(current_point, direction, distance)

    print(f'From {current_point} to {new_point} going {direction} by {distance}: {zero_passes}')
    current_point=new_point
    zero_count += zero_passes

print(f'Zero count is {zero_count}')

# Result: wrong first time (6272, was too high)
# Second guess 5927 was too low.
# Third guess: 5937: That's not the right answer; your answer is too low.
#   Curiously, it's the right answer for someone else; you might be logged in to the wrong account
#   or just unlucky. In any case, you need to be using your puzzle input.
# 
# 
