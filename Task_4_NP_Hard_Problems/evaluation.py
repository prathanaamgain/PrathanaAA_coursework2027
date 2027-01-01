import itertools
import time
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
# Greedy Nearest Neighbour
def nearest_neighbour():
    unvisited = set(range(1, len(cities)))
    route = [0]
    while unvisited:
        current = route[-1]
        next_city = min(
            unvisited,
            key=lambda city: distances[current][city]
        
        route.append(next_city)
        unvisited.remove(next_city)
    return route
# 2-opt Local Search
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
# Exact solution using brute force
def brute_force():
    best_route = None
    best_distance = float("inf")

    for permutation in itertools.permutations(range(1, len(cities))):
        route = [0] + list(permutation)
        distance = calculate_distance(route)

        if distance < best_distance:
            best_distance = distance
            best_route = route
    return best_route, best_distance
def show_route(route):
    return " -> ".join(cities[i] for i in route + [route[0]])
# Measure Greedy runtime
start = time.perf_counter()
greedy_route = nearest_neighbour()
greedy_time = (time.perf_counter() - start) * 1000

# Measure 2-opt runtime, starting from Greedy route
start = time.perf_counter()
improved_route = two_opt(greedy_route)
two_opt_time = (time.perf_counter() - start) * 1000

# Measure brute-force runtime
start = time.perf_counter()
exact_route, exact_distance = brute_force()
brute_time = (time.perf_counter() - start) * 1000

print("TSP HEURISTIC EVALUATION")
print("-----------------------")

print("\nGreedy Nearest Neighbour")
print("Route:", show_route(greedy_route))
print("Distance:", calculate_distance(greedy_route))
print("Runtime:", round(greedy_time, 4), "ms")

print("\n2-opt Local Search")
print("Route:", show_route(improved_route))
print("Distance:", calculate_distance(improved_route))
print("Runtime:", round(two_opt_time, 4), "ms")

print("\nExact Brute-Force Solution")
print("Route:", show_route(exact_route))
print("Minimum Distance:", exact_distance)
print("Runtime:", round(brute_time, 4), "ms")
