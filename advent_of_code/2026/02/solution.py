import numpy as np

sequence = 'roygbvroygbv'

def calc(program):
    prev = None
    from_ix = 0
    dist = 0
    for char in program:
        to_ix = sequence.find(char, from_ix)
        if (to_ix == from_ix):
            d=6
        else:
            d = to_ix-from_ix
        prev = char
        dist += d
        from_ix = sequence.find(prev)
    return dist

def distance(char1, char2):
    if char1 == char2:
        return 6
    ix1 = sequence.find(char1)
    ix2 = sequence.find(char2, ix1)
    return ix2-ix1

def calc2(program):
    out = []
    char = 'r'
    remaining_chars = program

    while len(remaining_chars)>0:
        distances = [ distance(char, c) for c in remaining_chars]
        furthest = np.argmax(distances)
        char = remaining_chars[furthest]
        out.append(char)
        remaining_chars = remaining_chars[:furthest]+remaining_chars[furthest+1:]
    new_program = ''.join(out)
    dist = calc(new_program)
    print('dist=',dist, new_program)

calc2('rybryb') # 32, correct
print('-------')
calc2('vrvbvg') # 30, wrong, should be 33
print('-------')
calc2('groovyyoyo') # 53, wrong, should be 55
print('-------')
calc2('roygbvroygbvroygbv') # 103, right
print('-------')

with open('input.txt', 'r') as f:
    for line in f:
        calc2(line.rstrip())
