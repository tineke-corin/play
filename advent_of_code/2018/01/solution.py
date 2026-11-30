#(()) and ()() both result in floor 0.
#((( and (()(()( both result in floor 3.
#))((((( also results in floor 3.
#()) and ))( both result in floor -1 (the first basement level).
#))) and )())()) both result in floor -3.

def floor(str):
    floor = 0
    first_basement = None
    for ix, char in enumerate(str):
          if char == '(':
              floor += 1
          elif char == ')':
              floor -= 1
              if floor == -1 and first_basement is None:
                  first_basement = ix

    # if first_basement isn't none then it needs to have 1 added to it because the solution indices are 1-indexed not 0-indexed                  
    return floor, first_basement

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

