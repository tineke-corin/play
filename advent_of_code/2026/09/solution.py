plan1 = [
    "...#..",
    "......",
    "F...F.",
    "L..7..",
    "......",
    "...#..",
]
# Turn each row into an array of characters
for ix, r in enumerate(plan1):
    plan1[ix] = list(r)

plan2 = [
    "..........",
    ".|.F..|...",
    "..|....-..",
    "...L.F-..J",
    "L...#...-.",
    ".....-...|",
    "..7#L..|..",
    "|.........",
    "..||..-.-.",
    "..........",
]
for ix, r in enumerate(plan2):
    plan2[ix] = list(r)

def print_plan(plan):
    for r in plan:
        print(r)

def up_down(y, plan):
    return y>0, y<len(plan)-1
def left_right(x, plan):
    return x>0, x<len(plan[0])-1

def fill_in_board(plan):
    # create a copy of the original plan so we can tell which traces were given
    # and which were deduced
    original = plan
    
    iter_count = 0
    made_changes = False
    done = False
    
    # Easy cases are the four corners
    if plan[0][0] == '.':
        plan[0][0] = 'F'

    if plan[0][-1] == '.':
        plan[0][-1] = '7'

    if plan[-1][0] == '.':
        plan[-1][0] = 'L'

    if plan[-1][-1] == '.':
        plan[-1][-1] = 'J'

    while not done:
        made_changes = False
        for y, r in enumerate(plan):
            for x, c in enumerate(r):
                # if it's not unknown then we don't need to do anything with it
                if c != '.':
                    continue

                # these just mean that we're not at the edge
                can_look_up, can_look_down = up_down(y, plan)
                can_look_left, can_look_right = left_right(x, plan)

                # names with _c mean there's actually a connector in that spot
                # that we could join to. names without mean there's either a joinable
                # connector or an unknown
                up_c = can_look_up and plan[y-1][x] in ['F','7','|']
                down_c = can_look_down and plan[y+1][x] in ['J','L','|']
                left_c = can_look_left and plan[y][x-1] in ['F','L','-']
                right_c = can_look_right and plan[y][x+1] in ['J','7','-']

                # collect all the possible options and only place an option
                # if it's the only one
                options = set()

                if left_c and up_c:
                    options.add('J')
                if left_c and down_c:
                    options.add('7')
                if right_c and up_c:
                    options.add('L')
                if right_c and down_c:
                    options.add('F')
                if up_c and down_c:
                    options.add('|')
                if left_c and right_c:
                    options.add('-')

                if len(options) == 1:
                    (elt,) = options
                    plan[y][x] = elt
                    made_changes = True
                    continue

                options = set()
                up = can_look_up and plan[y-1][x] in ['.','F','7','|']
                down = can_look_down and plan[y+1][x] in ['.','J','L','|']
                left = can_look_left and plan[y][x-1] in ['.','F','L','-']
                right = can_look_right and plan[y][x+1] in ['.','J','7','-']

                if left and up:
                    options.add('J')
                if left and down:
                    options.add('7')
                if right and up:
                    options.add('L')
                if right and down:
                    options.add('F')
                if up and down:
                    options.add('|')
                if left and right:
                    options.add('-')

                if len(options) == 1:
                    (elt,) = options
                    plan[y][x] = elt
                    made_changes = True
                    continue

        iter_count += 1
        print(iter_count, made_changes)
        print_plan(plan)
        print('------')
        if not made_changes:
            print('no changes on this loop, done')
            done = True
            break  
    return plan

def get_cost(plan):
    total_cost = 0
    for y, r in enumerate(plan):
        for x, c in enumerate(r):
            elt = plan[y][x]
            cost = 0
            match elt:
                case '|':
                    cost=2
                case '-':
                    cost=3
                case 'F':
                    cost=5
                case '7':
                    cost=7
                case 'L':
                    cost=11
                case 'J':
                    cost=13
                case _:
                    cost=0
            pf = 1 + y + (1000*x)
            c = cost * pf
            print(f'{cost} * (1+ {y} + 1000 * {x}) = {c}')
            total_cost += c
    return total_cost

#out1 = fill_in_board(plan1)
#print_plan(out1)

out2 = fill_in_board(plan2)
print_plan(out2)

tiny_board = [
"F-7",
"|#|",
"L-J",
]
for ix, r in enumerate(tiny_board):
    tiny_board[ix] = list(r)

print(get_cost(tiny_board))
print(get_cost(out2))

# woohoo, got the test cases. Now for the input file
# 
print('-----')
input = []
with open('input.txt', 'r') as f:
    for line in f:
        input.append(list(line.rstrip()))
out = fill_in_board(input)
print(get_cost(out))

