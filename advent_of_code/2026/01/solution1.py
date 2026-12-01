import numpy as np

raw = []
with open('input.txt', 'r') as f:
    for line in f:
        raw.append(int(line))

top = max(raw)
arr = np.zeros((top+1, ))

for value in raw:
    arr[value] += 1
top1 = np.argmax(arr)
arr[top1] = 0
top2 = np.argmax(arr)
arr[top2] = 0
top3 = np.argmax(arr)

print(top1 * top2 * top3)
