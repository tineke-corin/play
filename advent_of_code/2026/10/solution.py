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

def follow(reg, x, y, direction, path):
    x2, y2 = step(reg, x, y, direction)

    path.append(direction)
    if get_cell(reg, x2, y2) == 'S':
        path.append('S')
        print('found the S, returning')
        return path

    next_steps = paths_from(reg, x2, y2, path[-1])
    if len(next_steps) == 0:
        # print('no steps to take, returning None')
        return None
    
    for n in next_steps:
        if n == opposite(path[-1]):
            # print('not going to', n, 'after', path[-1])
            continue
        # recurse
        # print('next step', n)
        #x = input()
        path = follow(reg, x2, y2, n, path)
        if path is None:
            return path
        if path[-1] == 'S':
            return path
    return path

def traverse(reg):
    robot_positions = set()
    for y, line in enumerate(reg):
        for x, c in enumerate(line):
            if c == '@':
                robot_positions.add( (x,y) )
    print('found robots:', robot_positions)
    distances = []

    for robot in robot_positions:
        start_x, start_y = robot

        paths = set()

        x, y = start_x, start_y
        next_steps = paths_from(reg, x, y, '.')

        for d in next_steps:
            path = follow(reg, x, y, d, [])
            if path is not None:
                paths.add( ''.join(path) )

        if len(paths) > 0:
            print(f'all paths for robot at {start_x} {start_y}: {paths}')
            shortest = min(paths, key=len)
            print('shortest path for robot = ', shortest)
            # each path is actually 1 step too long because it
            # includes the shelter
            distances.append(len(shortest)-1)

    print('all distances', distances)
    d = sum(distances)
    print(d)
    return d

s1 = traverse(test_region_1)
s2 = traverse(test_region_2)
#s3 = traverse(test_region_3)
#print(s1 * s2 * s3)


