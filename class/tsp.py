import math

def distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def tsp_nearest_neighbor(cities, start=0):
    n = len(cities)
    visited = [False] * n
    tour = [start]
    visited[start] = True
    total_distance = 0.0
    current = start

    for _ in range(n - 1):
        nearest_city = None
        min_dist = float('inf')

        for candidate in range(n):
            if not visited[candidate]:
                d = distance(cities[current], cities[candidate])
                if d < min_dist:
                    min_dist = d
                    nearest_city = candidate

        tour.append(nearest_city)
        visited[nearest_city] = True
        total_distance += min_dist
        current = nearest_city

    # Return to starting city
    total_distance += distance(cities[current], cities[start])
    tour.append(start)

    return tour, total_distance


# Example usage: coordinates (x, y) for 5 cities
cities = [(0, 0), (2, 4), (5, 2), (6, 6), (1, 7)]
tour, dist = tsp_nearest_neighbor(cities)

print("TSP Tour:", tour)
print(f"Total Distance: {dist:.2f}")
