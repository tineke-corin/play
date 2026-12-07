import networkx
import matplotlib.pyplot as plt
import numpy as np
import math

g = networkx.Graph()

test_lines = [
'7-8',
'6-9,8',
'1-4,6',
'5-7,6,2',
'9-2,4',
'3-1',
'8-3',
]
test_lines_25 = [
'1-2,6',
'2-1,3,7',
'3-2,4,8',
'4-3,9,5',
'5-4,10',
'9-10,8,4,14',
'8-3,7,9,13',
'7-2,6,8,12',
'6-1,7,11',
'11-6,12,16',
'12-7,11,13,17',
'13-12,8,18,14',
'14-9,13,15,19',
'15-10,20,14',
'20-15,19,25',
'19-20,18,14,24',
'18-13,17,23,19',
'17-18,12,16,22',
'16-11,17,21',
'21-16,22',
'22-21,17,23',
'23-22,18,24',
'24-19,23,25',
'25-20,24'
]
real_lines = []

# this graph has 1577 nodes and 9133 edges
with open('input.txt', 'r') as f:
    for r in f:
        real_lines.append(r.rstrip())

lines = real_lines

for line in lines:
    f, t = line.split("-")
    all_t = t.split(",")
    g.add_node(f)
    for e in all_t:
        if e != ',':
            g.add_node(e)
            g.add_edge(f, e)

# finding the central node:
# when the graph is this small, the central node is the only one with four edges
# but the actual input won't be this small
#
# Instructions say that the grid is square so it should have exactly four corner nodes
# that each have only 2 edges connected to them.
# 
# any node with less than 4 edges out of it is on the edge of the grid
# any node with only 2 edges coming off it is a corner, there should be four of these
# 
# the 2 paths between each pair of opposite corners will have to go through the
# central node, and intersect at it 

side_length = math.sqrt(len(g.nodes()))
straight_thru_length = side_length-1
print('sides', side_length, 'straight through', straight_thru_length)

corner_nodes = [node for node, degree in g.degree() if degree == 2]
print('corner nodes are', corner_nodes)

# ['1127', '483', '1619', '64']

adjacent_corners = dict.fromkeys(corner_nodes)
sides = dict.fromkeys(corner_nodes)
for n in sides.keys():
    sides[n] = dict.fromkeys(corner_nodes)
    adjacent_corners[n] = []
    for n2 in sides[n].keys():
        sides[n][n2] = list()

for cn in corner_nodes:
    for cn2 in corner_nodes:
        if cn != cn2:
            p = networkx.shortest_path(g, cn, cn2)            
            if len(p) == side_length:
                sides[cn][cn2] = p
                adjacent_corners[cn].append(cn2)

print('adjacent corners', adjacent_corners)
print('paths', sides)

mid_points = set()
for k in sides.keys():
    vals = sides[k].values()
    for s in vals:
        if len(s) > 0:
            mid_points.add(s[len(s)//2])

print('mid points', mid_points)

disectors = []
for m in mid_points:
    for m2 in mid_points:
        if (m != m2):
            path = set(networkx.shortest_path(g, m, m2))
            disectors.append(path)

#print(disectors)
print('there are ', len(disectors), 'disectors')

# a disector is only a disector if it's not also an edge
# disectors = [ d for d in disectors if d not in sides ]
print(disectors)

intersections = {}

for d in disectors:
    for d2 in disectors:
        int = d.intersection(d2)
        if len(int) == 1:
            i = list(int)[0]
            print('intersection', i)
#            if intersections[f'{i}'] is not None:
#                intersections[f'{i}'] += 1
#            else:
#                intersections[f'{i}'] = 1

print(intersections)

# first attempt: 1383. too low
# second attempt: 295. this is too low

# diagonal intersections aren't working. if we know all the nodes along each of the edges
# and can pick the ones that are halfway along each edge, then the central node should have
# paths to each of thoes edge nodes that are exactly 40 steps long. Does that help?

# 1681 nodes - 41 along each edge
# edges = (40*40) vertically and (40*40) horizontally = 3200, but nx says 3280

print(g)
networkx.draw_networkx(g, with_labels=True)
plt.show()


