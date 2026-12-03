import numpy as np

def countSquares(raw):
    rows = len(raw)
    columns = len(raw[0])

    map = np.array( [
                        [ c for c in line ] for line in raw
                    ] )
    count = 0

    k_size = rows
    while k_size > 1:
        # print('k_size=', k_size)
        for y in range(0, rows+1):
            # for each column in the map
            for x in range(0, columns+1):
              area = map[y:y+k_size, x:x+k_size]
              #print(area)
              #print(area[0][0], area[0][-1], area[-1][0], area[-1][-1])
              if area[0][0]=='#' and area[0][-1]=='#' and area[-1][0]=='#' and area[-1][-1] == '#':
                 count += 1 
              if x+k_size >= columns:
                  break
            if y+k_size >= rows:
                break
        k_size -= 1
            
    print('final count', count)
    


raw = [
'#...#',
'.....',
'.....',
'.....',
'#...#',
]
countSquares(raw)

raw = [
'.#..#',
'.....',
'.....',
'.#..#',
'.....',
]
countSquares(raw)

raw = [
'.....',
'.....',
'.##..',
'.##..',
'.....',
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
print('-----')

raw = [
'#..#',
'.##.',
'.##.',
'#..#',
]
countSquares(raw)

raw = [
'#...#',
'.....',
'..#.#',
'.....',
'#.#.#',
]
countSquares(raw)

raw = [
'#...#..',
'.......',
'..#...#',
'.......',
'#...#..',
'.......',
'..#...#'
]
countSquares(raw)


raw = [
'.##..',
'.##.#',
'.....',
'#.##.',
'..##.',
]
countSquares(raw)
print('-----')

raw = [
'#.#.#',
'.....',
'#.#.#',
'.....',
'#.#.#',
] 
countSquares(raw)
print('-----')


raw = []
with open('input.txt', 'r') as f:
    for line in f:
        raw.append(line.rstrip())
countSquares(raw)
