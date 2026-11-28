import heapq
import math


def dijkstra(graph, source):
    """Compute shortest distances and predecessors from source."""
    if source not in graph:
        raise ValueError(f"Unknown source location: {source}")

    distances = {node: math.inf for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    priority_queue = [(0, source)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance != distances[current_node]:
            continue

        for neighbor, edge_weight in graph[current_node].items():
            new_distance = current_distance + edge_weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distances, previous


def reconstruct_path(previous, source, destination):
    """Reconstruct a shortest path returned by Dijkstra."""
    if source == destination:
        return [source]

    path = []
    current = destination

    while current is not None:
        path.append(current)
        if current == source:
            break
        current = previous.get(current)

    if not path or path[-1] != source:
        return []

    return list(reversed(path))


def all_pairs_shortest_paths(graph):
    """Run Dijkstra from every vertex to build a distance matrix."""
    distances = {}
    predecessors = {}

    for source in graph:
        distances[source], predecessors[source] = dijkstra(graph, source)

    return distances, predecessors
