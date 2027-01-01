
import heapq

# Telecommunication network
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}

def prim(graph, start):
    visited = set()
    min_heap = [(0, start, None)]
    mst = []
    total_cost = 0

    while min_heap:
        weight, node, parent = heapq.heappop(min_heap)

        if node in visited:
            continue

        visited.add(node)

        if parent is not None:
            mst.append((parent, node, weight))
            total_cost += weight

        for neighbour, edge_weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    min_heap, (edge_weight, neighbour, node)
                )

    return mst, total_cost


mst, total_cost = prim(graph, 'A')

print("Minimum Spanning Tree (MST):")
for u, v, weight in mst:
    print(f"{u} - {v}: {weight} ms")

print("Total Connection Cost:", total_cost, "ms")
