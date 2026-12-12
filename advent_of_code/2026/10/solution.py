from anytree import Node, RenderTree, search
import math

test_input_1 = [
    "###################",
    "#@#...#@....#@....#",
    "#.#.#.#.###.#.#####",
    "#...#.#.#.#.#.#...#",
    "#.#####.#.#.#.#.#.#",
    "#....S#...#S#...#S#",
    "###################",
]
test_region_1 = []
for line in test_input_1:
    test_region_1.append(list(line))

test_input_2 = [
    "#########################",
    "#@..#.#@....#@..#.#@....#",
    "#.###.#.#####.#.#.#####.#",
    "#.....#.#...#.#.#.#.#...#",
    "#####.#.#.###.###.#.#.###",
    "#....S#....S#....S#....S#",
    "#########################",
]
test_region_2 = []
for line in test_input_2:
    test_region_2.append(list(line))

test_input_3 = [
    "#########################",
    "#@..#...#@....#.#@......#",
    "#.#.#.#.#.#####.#.#.#####",
    "#.#...#.#.#.....#.#.....#",
    "#.#######.#.###.#.#####.#",
    "#...#...#.#...#.#.#...#.#",
    "#.#.#.###.###.#.#.###.#.#",
    "#.#....S#.....#S#...#..S#",
    "#########################",
]
test_region_3 = []
for line in test_input_3:
    test_region_3.append(list(line))
    
# Any sub-regions totally separated by # walls are isolated from each other, and
# robots will only have to compete with other robots within sub-regions.
# Is that worth figuring out? It will mean we know the maximum length of paths we
# need to search.

def get_cell(region, x, y):
    try:
        return region[y][x]
    except KeyError:
        return None

def paths_from(region, x, y, last_d):
    nexts = set()
    cu = get_cell(region, x, y-1)
    if (cu is not None and cu in ['S', '.'] and last_d != 'D'):
        nexts.add('U')
    cd = get_cell(region, x, y+1)
    if (cd is not None and cd in ['S', '.'] and last_d != 'U'):
        nexts.add('D')
    cl = get_cell(region, x-1, y)
    if (cl is not None and cl in ['S', '.'] and last_d != 'R'):
        nexts.add('L')
    cr = get_cell(region, x+1, y)
    if (cr is not None and cr in ['S', '.'] and last_d != 'L'):
        nexts.add('R')
    return nexts

def step(region, x, y, direction):
    if direction == 'D':
        return x, y+1
    elif direction == 'U':
        return x, y-1
    elif direction == 'L':
        return x-1, y
    elif direction == 'R':
        return x+1, y

def opposite(d):
    if d == 'D':
        return 'U'
    if d == 'U':
        return 'D'
    if d == 'L':
        return 'R'
    if d == 'R':
        return 'L'

def follow(reg, x, y, direction, instructions, path):
    x2, y2 = step(reg, x, y, direction)

    instructions.append(direction)
    path.append( (x2,y2))

    if get_cell(reg, x2, y2) == 'S':
        return instructions, path, True

    next_steps = paths_from(reg, x2, y2, path[-1])
    if len(next_steps) == 0:
        # print('no steps to take, returning None')
        return instructions, path, False 
    
    for n in next_steps:
        if n == opposite(path[-1]):
            continue

        instructions, path, success = follow(reg, x2, y2, n, instructions, path)
        if success:
            return path
        else:
            # this path was a dead end
            # pop and return
            pass
    return path

def traverse(reg, robot):
    start_x, start_y = robot

    x, y = start_x, start_y
    next_steps = paths_from(reg, x, y, '.')

    for d in next_steps:
        insturctions, path = follow(reg, x, y, d, [], [])
    return 0



def do_it(region):    
    robot_positions = set()
    for y, line in enumerate(region):
        for x, c in enumerate(line):
            if c == '@':
                robot_positions.add( (x,y) )
    print('found robots:', robot_positions)
    distances = []

    for robot in robot_positions:
        rd = traverse(region, robot)
        distances.append(rd)
    
    print('all distances', distances)
    d = sum(distances)
    print(d)
    return d

#s1 = do_it(test_region_1)
#s2 = traverse(test_region_2)
#s3 = traverse(test_region_3)
#print(s1 * s2 * s3)

# ---------------------------------------------------------------
# I have the robot's start position (x,y)
# I move one step using direction X to position (z,w)  ->  instructions now = [X] and path = ( (x,y), (z,w) )
# I move one step using direction X to position (p,q)  ->  instructions now = [X,X] and path = ( (x,y), (z,w), (p,q) )
# I realise this is a dead end, and I pop the last steps -> instructions now = [X] and path =  ( (x,y), (z,w) )
# There was another possible next step so I move in direction Y to point (m,n) -> instructions now = [X,Y] and path = ( (x,y), (z,w), (m,n) )


# build a tree?
#
#   D --> DD -> DDR -> DDRR -> DDRRU -> DDRRUU -> DDRRUUU -> DDRRUUUR -> DDRRUUURR -> Dead end
#         |- -> DDD -> DDDR -> DDDRR -> DDDRRR -> DDDRRRS -> this is good
#   


def add_children(node, region, x, y, last):
    next_steps = paths_from(region, x, y, last)
    for d in next_steps:
        x2, y2 = step(region, x, y, d)
        n = Node( (x2, y2, region[y2][x2]), parent=node)
        if (region[y2][x] != 'S'):
            add_children(n, region, x2, y2, d)
    return node

def tree(region, robot):
    x, y = robot
    root = Node( (x, y, '@') )

    add_children(root, region, x, y, '.')

    #for p, f, n in RenderTree(root):
    #    print("%s%s" % (p, n.name))

    return root

def get_char(node_name):
    x, y, char = node_name
    return char

def process_region(region):
    robot_positions = set()
    for y, line in enumerate(region):
        for x, c in enumerate(line):
            if c == '@':
                robot_positions.add( (x,y) )
    print('this region has', len(robot_positions), 'robots')
    all_robot_min_instructions = []

    for r in robot_positions:
        root = tree(region, r)
        distances = []
    
        # which branches of the tree end in an S?
        s_nodes = search.findall(root, filter_=lambda node: get_char(node.name) == 'S')

        for n in s_nodes:
            # print('path:', n)
            dist = len(n.path)-1
            distances.append(dist)

        all_robot_min_instructions.append(min(distances))

    print(all_robot_min_instructions)
    s = sum(all_robot_min_instructions)
    print('total for all robots=', sum(all_robot_min_instructions))
    return s

#vals = []
#vals.append(process_region(test_region_1))
#vals.append(process_region(test_region_2))
#vals.append(process_region(test_region_3))
#print(math.prod(vals))

# 1
#   1: 16
#   2: 16
#   3: 12
#   4: 16 

regions = []
with open('input.txt', 'r') as f:
    current_region = []
    for line in f:
        if (len(line.rstrip()) == 0):
            # new region
            regions.append(current_region)
            current_region = []
        else:
            current_region.append(list(line.rstrip()))
    regions.append(current_region)

vals = []
for r in regions:
    vals.append(process_region(r))

print(math.prod(vals))

# 50918400:  too low


