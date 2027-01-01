cities = ["A", "B", "C", "D", "E"]

distances = [
    [0,  10, 15, 20, 25],
    [10, 0,  35, 25, 17],
    [15, 35, 0,  30, 20],
    [20, 25, 30, 0,  15],
    [25, 17, 20, 15, 0]
]

def nearest_neighbour():
    unvisited = set(range(1, len(cities)))
    route = [0]

    while unvisited:
        current = route[-1]

        next_city = min(
            unvisited,
            key=lambda city: distances[current][city]
        )

        route.append(next_city)
        unvisited.remove(next_city)

    return route


def calculate_distance(route):
    total = 0

    for i in range(len(route)):
        total += distances[route[i]][route[(i + 1) % len(route)]]

    return total


route = nearest_neighbour()

print("Greedy Nearest Neighbour")
print("Route:", " -> ".join(cities[i] for i in route + [route[0]]))
print("Total Distance:", calculate_distance(route))
