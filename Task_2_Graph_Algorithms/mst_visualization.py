
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'C', 1),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'E', 2)
]

G.add_weighted_edges_from(edges)

mst = nx.minimum_spanning_tree(G)

pos = nx.spring_layout(G, seed=42)

nx.draw(
    G, pos, with_labels=True,
    node_color='lightblue',
    node_size=1200,
    font_size=12
)

nx.draw_networkx_edges(
    G, pos,
    edgelist=mst.edges(),
    edge_color='green',
    width=3
)

labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.title("Minimum Spanning Tree - Prim's Algorithm")
plt.show()
