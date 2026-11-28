from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import all_pairs_shortest_paths
from algorithms.tsp import nearest_neighbor_tsp


def create_courier_plan(parcels, capacity, graph, start_location):
    """Integrate sorting, knapsack, Dijkstra and nearest-neighbor TSP."""
    sorted_parcels = merge_sort_parcels(parcels)

    for parcel in sorted_parcels:
        if parcel["location"] not in graph:
            raise ValueError(
                f"Parcel {parcel['id']} has unknown location {parcel['location']}"
            )

    selected, total_value, total_weight, dp_table = knapsack_01(
        sorted_parcels, capacity
    )

    # Visit each selected delivery location only once, even if multiple
    # selected parcels share the same destination.
    delivery_locations = sorted({p["location"] for p in selected})

    distances, predecessors = all_pairs_shortest_paths(graph)

    # TSP only needs the depot and destinations of selected parcels.
    required_nodes = [start_location] + [
        location for location in delivery_locations
        if location != start_location
    ]
    distance_matrix = {
        source: {destination: distances[source][destination]
                 for destination in required_nodes}
        for source in required_nodes
    }

    if len(required_nodes) == 1:
        route, route_distance = [start_location, start_location], 0
    else:
        route, route_distance = nearest_neighbor_tsp(
            distance_matrix, start_location
        )

    # Expand each TSP leg into its actual shortest road path.
    expanded_route = []
    for index in range(len(route) - 1):
        leg_source = route[index]
        leg_destination = route[index + 1]
        previous = predecessors[leg_source]

        node = leg_destination
        reverse_path = [node]
        while node != leg_source:
            node = previous[node]
            if node is None:
                raise ValueError("Unable to reconstruct a route leg.")
            reverse_path.append(node)

        leg = list(reversed(reverse_path))
        if index == 0:
            expanded_route.extend(leg)
        else:
            expanded_route.extend(leg[1:])

    return {
        "sorted_parcels": sorted_parcels,
        "selected_parcels": selected,
        "total_value": total_value,
        "total_weight": total_weight,
        "dp_table": dp_table,
        "delivery_locations": delivery_locations,
        "all_distances": distances,
        "predecessors": predecessors,
        "route": route,
        "expanded_route": expanded_route,
        "route_distance": route_distance
    }
