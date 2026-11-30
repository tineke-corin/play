#(()) and ()() both result in floor 0.
#((( and (()(()( both result in floor 3.
#))((((( also results in floor 3.
#()) and ))( both result in floor -1 (the first basement level).
#))) and )())()) both result in floor -3.

def floor(str):
    floor = 0
    for char in str:
          if char == '(':
              floor += 1
          elif char == ')':
              floor -= 1
    return floor

with open('input.txt', 'r') as f:
  for line in f:
      print(floor(line))

print(floor('(())'), 'should be 0')
print(floor('()()'), 'should be 0')
print(floor('((('), 'should be 3')
print(floor('(()(()('), 'should be 3')
print(floor('())'), 'should be -1')
print(floor('))('), 'should be -1')
print(floor(')))'), 'should be -3')
print(floor(')())())'), 'should be -3')

