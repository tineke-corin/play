def calc(w, h, l):
    side1 = w*h
    side2 = h*l
    side3 = w*l
    smallest = min(side1, side2, side3)
    return 2*side1 + 2*side2 + 2*side3 +smallest

print(calc(2,3,4), 'should be 58')
print(calc(1,1,10), 'should be 43')

with open('input.txt', 'r') as f:
    tot = 0
    for line in f:
        h, w, l = line.split('x')
        req = calc(int(h), int(w), int(l))
        tot += req
    print('tot', tot)


