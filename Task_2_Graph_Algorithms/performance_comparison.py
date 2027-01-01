import time
import heapq
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}
edges = [
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('C', 'B', 1),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'E', 2)
]
vertices = list(graph.keys())
def dijkstra():
    distances = {v: float('inf') for v in vertices}
    distances['A'] = 0
    queue = [(0, 'A')]
    while queue:
        dist, node = heapq.heappop(queue)
        if dist > distances[node]:
            continue
        for neighbour, weight in graph[node]:
            new_dist = dist + weight
            if new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                heapq.heappush(queue, (new_dist, neighbour))
def prim():
    visited = set()
    queue = [(0, 'A')]
    total = 0
    while queue:
        weight, node = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        total += weight
        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                heapq.heappush(queue, (cost, neighbour))
def bellman_ford():
    distances = {v: float('inf') for v in vertices}
    distances['A'] = 0
    for _ in range(len(vertices) - 1):
        for u, v, weight in edges:
            if distances[u] != float('inf'):
                distances[v] = min(
                    distances[v],
                    distances[u] + weight
                )
algorithms = {
    "Dijkstra": dijkstra,
    "Prim": prim,
    "Bellman-Ford": bellman_ford
}
print("Algorithm Performance Comparison")
print("--------------------------------")
for name, algorithm in algorithms.items():
    start = time.perf_counter()
    for _ in range(10000):
        algorithm()
    end = time.perf_counter()
    average_ms = ((end - start) / 10000) * 1000
    print(f"{name}: {average_ms:.6f} ms")
