def wrapping(w, h, l):
    side1 = w*h
    p1 = w+h+w+h
    side2 = h*l
    p2 = h+l+h+l
    side3 = w*l
    p3 = w+l+w+l
    smallest = min(side1, side2, side3)
    smallest_perimeter = min(p1, p2, p3)
    wrapping = 2*side1 + 2*side2 + 2*side3 + smallest
    v = h*w*l
    return wrapping, (smallest_perimeter + v)

print(wrapping(2,3,4), 'should be 58, 34')
print(wrapping(1,1,10), 'should be 43, 14')

with open('input.txt', 'r') as f:
    tot_w = 0
    tot_r = 0
    for line in f:
        h, w, l = line.split('x')
        w, r = wrapping(int(h), int(w), int(l))
        tot_w += w
        tot_r += r
    print('tot', tot_w, tot_r)


