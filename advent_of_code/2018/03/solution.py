import numpy as np

def deliveries(str):
    counts = {}
    current_loc = np.array((0,0))
    counts['0_0'] = 1
    for char in str:
        if char == '^':
            current_loc += np.array((0,1))
        elif char == 'v':
            current_loc -= np.array((0, 1))
        elif char == '>':
            current_loc += np.array((1, 0))
        elif char == '<':
            current_loc -= np.array((1, 0))
        print('Moved', char, 'to', current_loc)
        k = f'{current_loc[0]}_{current_loc[1]}'
        if (counts.get(k) is not None):
            counts[k] += 1
        else:
            counts[k] = 1
    return counts

counts = deliveries('>')
print('----')
deliveries('^>v<')
print('----')
counts = deliveries('^v^v^v^v^v')
print(counts)

with open('input.txt', 'r') as f:
    for line in f:
        counts = deliveries(line)
        print(counts)
        print(len(counts.keys()))
