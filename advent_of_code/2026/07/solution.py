import re
from collections import deque

test_instructions = [
    'A is at 10606,13707',
    'B is +17,-161 from A',
    'C is -91,+60 from D',
    'E is at 10379,13888',
    'G is +0,-0 from H',
    'SHOVEL is between F and C',
    'F is at 9960,13817',
    'D is between E and B'
]

real_instructions = []
with open('input.txt', 'r') as f:
    for line in f:
        real_instructions.append(line.rstrip())

instr = real_instructions

instructions_by_target = {}
for line in instr:
    m = re.search(r"^(\w+) is (.*)?", line)
    name = m.groups()[0]
    try:
        existing = instructions_by_target[name]
        existing.append(line)
    except KeyError:
        instructions_by_target[name] = [ line ]

def is_at_instr(str):
    return re.search('is at', str) is not None

def is_between_instr(str):
    return re.search('is between', str) is not None

def is_from_instr(str):
    m = re.search(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", str)
    return m is not None

def get_at_pos(i):
    name, position = i.split(' is at ')
    x,y=position.split(',')
    return name, (x,y)

def betweens(i):
    _, rest = i.split(' is between ')
    other1, other2 = rest.split(' and ')
    return other1, other2

def froms(i):
    m = re.search(r"^(\w+) is ([-+]?\d+),([-+]?\d+) from (\w+)$", i)
    if m is not None:
        _name = m.groups()[0]
        x = m.groups()[1]
        y = m.groups()[2]
        other = m.groups()[3]
        return other, x, y
    else:
        return None, None, None

# start with the SHOVEL instruction. it will depend on one or two other
# instructions, either an 'is between' or an 'is ... from'

locations = {}
dependencies = deque()

def known_location(name):
    try:
        return locations[name]
    except KeyError:
        return None

shovel = instructions_by_target['SHOVEL'][0]
#print(shovel)

if is_between_instr(shovel):
    other1, other2 = betweens(shovel)
    #print('shovel dependencies', other1, other2)
    dependencies.append(other1)
    dependencies.append(other2)
elif is_from_instr(shovel):
    other, _, _ = froms(shovel)
    #print('shovel dependency', other)
    dependencies.append(other)

current_instruction = shovel

#print(instructions_by_target)
#print(dependencies)

while dependencies:
    d = dependencies.popleft()
    #print('popped', d)
    if (d is None):
        continue
    instr = instructions_by_target[d]
    # there could be more than one instruction per target?
    for i in instr:
        if is_at_instr(i):
            _, p = get_at_pos(i)
            locations[d] = p
        elif is_between_instr(i):
            other1, other2 = betweens(i)
            p1 = known_location(other1)
            if p1 is None:
                #print('new dependency', other1)
                dependencies.append(other1)
                #print('re-enqueue existing dependency', d)
                dependencies.append(d)
            p2 = known_location(other2)
            if p2 is None:
                #print('new dependency', other2)
                dependencies.append(other2)
                #print('re-enqueue existing dependency', d)
                dependencies.append(d)
            if p1 is not None and p2 is not None:
                # we can calculate the location
                #print('between calc', p1, p2)
                x1, y1 = p1
                x2, y2 = p2
                loc = ((int(x1)+int(x2))/2, (int(y1)+int(y2))/2)
                locations[d] = loc
        elif is_from_instr(i):
            other, x, y = froms(i)
            p = known_location(other)
            if p is None:
                #print('new dependency', other)
                dependencies.append(other)
                #print('re-enqueue existing dependency', d)
                dependencies.append(d)
            else:
                # calculate the location of current_instruction now
                #print('from calculation', other, p, x, y)
                x1, y1 = p
                loc = (int(x)+int(x1), int(y)+int(y1))
                locations[d] = loc
    #print(dependencies)

#print('locations', locations)


if is_between_instr(shovel):
    other1, other2 = betweens(shovel)
    p1 = known_location(other1)
    p2 = known_location(other2)
    x1, y1 = p1
    x2, y2 = p2
    loc = ((int(x1)+int(x2))/2, (int(y1)+int(y2))/2)
    print('shovel is at', loc)
   
elif is_from_instr(shovel):
    other, x, y = froms(shovel)
    p = known_location(other)
    x1, y1 = p
    loc = (int(x)+int(x1), int(y)+int(y1))
    print('shovel is at', loc)
