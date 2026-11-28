def nearest_neighbor_tsp(distance_matrix, start):
    """
    Approximate a round-trip TSP route using Nearest Neighbor.
    distance_matrix[u][v] must contain shortest-path distances.
    """
    if start not in distance_matrix:
        raise ValueError(f"Unknown starting location: {start}")

    unvisited = set(distance_matrix.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        reachable = [
            (distance_matrix[current][candidate], candidate)
            for candidate in unvisited
            if distance_matrix[current][candidate] != float("inf")
        ]

        if not reachable:
            raise ValueError("Some delivery locations are unreachable.")

        distance, next_location = min(reachable)
        total_distance += distance
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    # Return to depot to complete the delivery trip.
    return_distance = distance_matrix[current][start]
    if return_distance == float("inf"):
        raise ValueError("The depot cannot be reached from the final stop.")

    total_distance += return_distance
    route.append(start)

    return route, total_distance
