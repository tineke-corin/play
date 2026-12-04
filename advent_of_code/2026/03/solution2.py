import numpy as np

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x},{self.y})'

class Square:
    def __init__(self, size, tl, tr, br, bl):
        self.size = size
        self.topLeft = tl
        self.topRight = tr
        self.bottomRight = br
        self.bottomLeft = bl
    def __str__(self):
        return f'{self.size}x{self.size}: TL {self.topLeft}, TR {self.topRight}, BR {self.bottomRight}, BL {self.bottomLeft}'

def nudge(square):
    square.topLeft.x += 1
    square.topRight.y += 1
    square.bottomRight.x -= 1
    square.bottomLeft.y -= 1
    return square

def drawSquare(square):
    s = np.full( (square.size,square.size), '.')
    s[square.topRight.y][square.topRight.x]='#'
    s[square.bottomRight.y][square.bottomRight.x]='#'
    s[square.topLeft.y][square.topLeft.x]='#'
    s[square.bottomLeft.y][square.bottomLeft.x]='#'
    print(s)
    return

def countSquares(raw):
    rows = len(raw)
    max_y = rows-1
    columns = len(raw[0])
    max_x = columns-1
    map = np.array( [
                        [ c for c in line ] for line in raw
                    ] )
    count = 0
    k_size = rows
    while k_size > 1:
        #print('k_size=', k_size)

        # for each row in the map
        for y in range(0, rows):
            if y+k_size-1 > max_y:
                break
            # for each column in the map
            for x in range(0, columns):
              if x+k_size-1 > max_x:
                  break
              area = map[y:y+k_size, x:x+k_size]
              square = Square(
                              k_size,
                              Point(0, 0),
                              Point(k_size-1,0),
                              Point(k_size-1,k_size-1),
                              Point(0, k_size-1)
                          )
              #print('un-rotated square:', square)
              #drawSquare(square)
              try:
                # First, check for a normally aligned square:
                if area[0][0]=='#' and area[0][-1]=='#' and area[-1][0]=='#' and area[-1][-1] == '#':
                    #print('match!')
                    count += 1
 
                for i in range(1, k_size-1):
                  square = nudge(square)
                  #print('rotated by', i, square)
                  #drawSquare(square)
                
                  if area[square.topLeft.y][square.topLeft.x]=='#' and area[square.topRight.y][square.topRight.x]=='#' and area[square.bottomRight.y][square.bottomRight.x] =='#' and area[square.bottomLeft.y][square.bottomLeft.x]=='#':
                    count += 1
                    #print('match!')
              except Exception as e:
                #print('next', e)
                pass
                 
        k_size -= 1
            
    print('final count', count)

#raw = [
#'#...#',
#'.....',
#'.....',
#'.....',
#'#...#',
#]
#countSquares(raw)

#raw = [
#'.#...',
#'....#',
#'.....',
#'#....',
#'...#.',
#]
#countSquares(raw)

raw = [
'..#..',
'.....',
'#...#',
'.....',
'..#..',
]
countSquares(raw)

raw = [
'#..#..#',
'.......',
'.......',
'#..#..#',
'.......',
'.......',
'#..#..#',
]
countSquares(raw)

raw = [
'..#....',
'....#..',
'.#....#',
'...#...',
'#....#.',
'..#....',
'....#..',
]
countSquares(raw)

raw = [
'#.###',
'.##.#',
'##.##',
'.#.#.',
'.##.#',
]
countSquares(raw)

raw = [
'#######',
'#######',
'#######',
'#######',
'#######',
'#######',
'#######',
]
countSquares(raw)

# s = Square(
#     5,
#     Point(0,0),
#     Point(4,0),
#     Point(4,4),
#     Point(0,4)
# )
# print(s)
# drawSquare(s)

# s1 = nudge(s)
# drawSquare(s1)

# s1 = nudge(s1)
# drawSquare(s1)

# s1 = nudge(s1)
# drawSquare(s1)

# s1 = nudge(s1)
# drawSquare(s1)

# s1 = nudge(s1)
# drawSquare(s1)

# raw = [
# '.#..#',
# '.....',
# '.....',
# '.#..#',
# '.....',
# ]
# countSquares(raw)

# raw = [
# '.....',
# '.....',
# '.##..',
# '.##..',
# '.....',
# ]
# countSquares(raw)

# raw = [
# '#.###',
# '.##.#',
# '##.##',
# '.#.#.',
# '.##.#',
# ]
# countSquares(raw)
# print('-----')

# raw = [
# '#..#',
# '.##.',
# '.##.',
# '#..#',
# ]
# countSquares(raw)

# raw = [
# '#...#',
# '.....',
# '..#.#',
# '.....',
# '#.#.#',
# ]
# countSquares(raw)

# raw = [
# '#...#..',
# '.......',
# '..#...#',
# '.......',
# '#...#..',
# '.......',
# '..#...#'
# ]
# countSquares(raw)


# raw = [
# '.##..',
# '.##.#',
# '.....',
# '#.##.',
# '..##.',
# ]
# countSquares(raw)
# print('-----')

# raw = [
# '#.#.#',
# '.....',
# '#.#.#',
# '.....',
# '#.#.#',
# ] 
# countSquares(raw)
# print('-----')


raw = []
with open('input.txt', 'r') as f:
    for line in f:
        raw.append(line.rstrip())
countSquares(raw)
