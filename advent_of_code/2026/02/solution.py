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
        print('I need to get to', char, to_ix, 'from ', prev, from_ix, 'd=', d)
        prev = char
        dist += d
        from_ix = sequence.find(prev)
    print(dist)

calc('obbvb')
calc('roygbv')
calc('vbgyor')
calc('vvvvvv')
print('----------')

with open('input.txt', 'r') as f:
    for line in f:
        calc(line.rstrip())
