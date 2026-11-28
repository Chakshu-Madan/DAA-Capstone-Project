from config import START_LOCATION, RESULTS_DIR
from modules.parcel_manager import load_parcels
from modules.graph_manager import load_graph
from modules.courier_planner import create_courier_plan


def print_dp_table(dp_table):
    print("\nDYNAMIC PROGRAMMING TABLE")
    print("Rows = parcels considered; columns = capacity (kg)")
    for row in dp_table:
        print(" ".join(f"{value:4}" for value in row))


def main():
    print("=" * 65)
    print("                    MINI-COURIER PLANNER")
    print("=" * 65)

    capacity, parcels = load_parcels()
    locations, graph, location_names = load_graph()

    if START_LOCATION not in graph:
        raise ValueError("Starting depot does not exist in the graph.")

    print(f"\nLoaded {len(parcels)} parcels.")
    print(f"Vehicle capacity: {capacity} kg")
    print(f"Loaded {len(locations)} locations and {sum(map(len, graph.values())) // 2} roads.")

    plan = create_courier_plan(parcels, capacity, graph, START_LOCATION)

    print("\nPHASE 2 - PARCEL PRIORITIZATION (MERGE SORT)")
    print("-" * 65)
    print(f"{'ID':<8}{'Priority':<10}{'Deadline':<12}{'Weight':<10}{'Value':<8}")
    for parcel in plan["sorted_parcels"]:
        print(f"{parcel['id']:<8}{parcel['priority']:<10}"
              f"{parcel['deadline_hours']:<12}{parcel['weight']:<10}{parcel['value']:<8}")

    print("\nPHASE 2 - OPTIMAL PACKING (0/1 KNAPSACK)")
    print("-" * 65)
    print("Selected parcels:", ", ".join(p["id"] for p in plan["selected_parcels"]) or "None")
    print(f"Total weight: {plan['total_weight']} / {capacity} kg")
    print(f"Maximum total value: {plan['total_value']}")
    print_dp_table(plan["dp_table"])

    print("\nPHASE 3 - SHORTEST PATHS (DIJKSTRA)")
    print("-" * 65)
    for destination in plan["delivery_locations"]:
        distance = plan["all_distances"][START_LOCATION][destination]
        print(f"{START_LOCATION} -> {destination}: {distance} km")

    print("\nPHASE 3 - DELIVERY ROUTE (NEAREST NEIGHBOR TSP)")
    print("-" * 65)
    route_names = [location_names[node] for node in plan["route"]]
    print(" -> ".join(route_names))
    print("Location IDs:", " -> ".join(plan["route"]))
    print(f"Total round-trip distance: {plan['route_distance']} km")

    print("\nPARCEL DELIVERY DETAILS")
    print("-" * 65)
    for parcel in plan["selected_parcels"]:
        print(f"{parcel['id']} -> {location_names[parcel['location']]}")

    print("\n" + "=" * 65)
    print("COURIER PLAN GENERATED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
