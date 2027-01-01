cities = ["A", "B", "C", "D", "E"]

distances = [
    [0,  10, 15, 20, 25],
    [10, 0,  35, 25, 17],
    [15, 35, 0,  30, 20],
    [20, 25, 30, 0,  15],
    [25, 17, 20, 15, 0]
]
def calculate_distance(route):
    total = 0

    for i in range(len(route)):
        total += distances[route[i]][route[(i + 1) % len(route)]]
    return total
def two_opt(route):
    best_route = route[:]
    improved = True
    while improved:
        improved = False
        for i in range(1, len(best_route) - 1):
            for j in range(i + 1, len(best_route)):
                new_route = (
                    best_route[:i]
                    + best_route[i:j + 1][::-1]
                    + best_route[j + 1:]
                )
                if calculate_distance(new_route) < calculate_distance(best_route):
                    best_route = new_route
                    improved = True
                    break
            if improved:
                break
    return best_route

# Initial route
initial_route = [0, 1, 2, 3, 4]

print("2-opt Local Search")
print("Initial Route:", " -> ".join(cities[i] for i in initial_route + [initial_route[0]]))
print("Initial Distance:", calculate_distance(initial_route))

improved_route = two_opt(initial_route)

print("Improved Route:", " -> ".join(cities[i] for i in improved_route + [improved_route[0]]))
print("Improved Distance:", calculate_distance(improved_route))
