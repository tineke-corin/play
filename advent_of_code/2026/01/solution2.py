import numpy as np

raw = []
with open('input.txt', 'r') as f:
    for line in f:
        raw.append(int(line))

top = max(raw)
arr = np.zeros((top+1, ))

for value in raw:
    arr[value] += 1

d = dict(enumerate(arr))
nonzero = { k: v for k, v in d.items() if v != 0}
print(nonzero)

min1 = min(nonzero.values())
k1 = next((k for k, v in nonzero.items() if v == min1), None)
print(k1, min1)

min2 = min([v for k, v in nonzero.items() if k != k1 and v >= min1])
k2 = next((k for k, v in nonzero.items() if k != k1 and v == min2), None)
print(k2, min2)

min3 = min([v for k, v in nonzero.items() if k != k2 and k != k1 and v >= min2])
k3 = next((k for k, v in nonzero.items() if k!= k1 and k != k2 and v == min3), None)
print(k3, min3)

print(k1 * k2 * k3)
