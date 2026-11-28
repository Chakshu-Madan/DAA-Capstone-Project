import json
from config import LOCATIONS_FILE


def load_graph():
    with open(LOCATIONS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    graph = {}
    location_names = {}
    for location in data["locations"]:
        location_id = location["id"]
        if location_id in graph:
            raise ValueError(f"Duplicate location ID: {location_id}")
        graph[location_id] = {}
        location_names[location_id] = location["name"]

    for road in data["roads"]:
        source = road["from"]
        destination = road["to"]
        distance = road["distance"]

        if source not in graph or destination not in graph:
            raise ValueError("Road references an unknown location.")
        if source == destination or distance <= 0:
            raise ValueError("Road must connect two different locations with positive distance.")
        if destination in graph[source] and graph[source][destination] != distance:
            raise ValueError(f"Conflicting road distances: {source} - {destination}")

        # Roads are bidirectional.
        graph[source][destination] = distance
        graph[destination][source] = distance

    return data["locations"], graph, location_names
