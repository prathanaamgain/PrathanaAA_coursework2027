vertices = ['A', 'B', 'C', 'D', 'E']

# Directed edges: (source, destination, latency)
edges = [
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('C', 'B', -1),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('D', 'E', 2),
    ('C', 'E', 10)
]

def bellman_ford(vertices, edges, start):
    distance = {v: float('inf') for v in vertices}
    distance[start] = 0

    # Relax edges V-1 times
    for _ in range(len(vertices) - 1):
        updated = False

        for u, v, weight in edges:
            if distance[u] != float('inf'):
                if distance[u] + weight < distance[v]:
                    distance[v] = distance[u] + weight
                    updated = True

        if not updated:
            break

    # Check for negative-weight cycle
    for u, v, weight in edges:
        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                print("Negative-weight cycle detected!")
                return

    print("Shortest Latency from Data Centre", start)
    for v in vertices:
        print(f"{start} to {v}: {distance[v]} ms")


print("NORMAL NETWORK:")
bellman_ford(vertices, edges, 'A')

print("\nNETWORK WITH NEGATIVE CYCLE:")

cycle_edges = edges + [('E', 'C', -12)]

bellman_ford(vertices, cycle_edges, 'A')
