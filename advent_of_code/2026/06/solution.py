import networkx
import matplotlib.pyplot as plt
import numpy as np

g = networkx.Graph()

lines = [
'7-8',
'6-9,8',
'1-4,6',
'5-7,6,2',
'9-2,4',
'3-1',
'8-3',
]

for line in lines:
    f, t = line.split('-')
    all_t = t.split(',')
    g.add_node(f)
    for e in t:
        if e != ',':
            g.add_node(e)
            g.add_edge(f, e)

# finding the central node:
# when the graph is this small, the central node is the only one with four edges
# but the actual input won't be this small

print(g)
networkx.draw_networkx(g, with_labels=True)
plt.show()
