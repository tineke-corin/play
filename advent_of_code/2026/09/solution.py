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

                can_connect_up, can_connect_down = up_down(y, plan)
                can_connect_left, can_connect_right = left_right(x, plan)

                up = can_connect_up and plan[y-1][x] in ['.','F','7','|']
                down = can_connect_down and plan[y+1][x] in ['.','J','L','|']
                left = can_connect_left and plan[y][x-1] in ['.','F','L','-']
                right = can_connect_right and plan[y][x+1] in ['.','J','7','-']

                up_left = up and left
                up_right = up and right
                down_left = down and left
                down_right = down and right
                # if only one of those is true, we have our option
                if up_left and not up_right and not down_left and not down_right:
                    plan[y][x] = 'J'
                    made_changes = True
                    continue
                if up_right and not up_left and not down_left and not down_right:
                    plan[y][x] = 'L'
                    made_changes = True
                    continue
                if down_left and not up_left and not up_right and not down_right:
                    plan[y][x] = '7'
                    made_changes = True
                    continue
                if down_right and not up_left and not up_right and not down_left:
                    plan[y][x] = 'F'
                    made_changes = True
                    continue

                if left and right and plan[y][x-1] != '.' and plan[y][x+1] != '.':
                    plan[y][x] = '-'
                    made_changes = True
                    continue
                if up and down and plan[y-1][x] != '.' and plan[y+1][x] != '.':
                    plan[y][x] = '|'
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

#out1 = fill_in_board(plan1)
#print_plan(out1)

out2 = fill_in_board(plan2)
print_plan(out2)
