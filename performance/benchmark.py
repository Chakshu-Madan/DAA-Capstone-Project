import csv
import random
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import all_pairs_shortest_paths
from algorithms.tsp import nearest_neighbor_tsp

def make_parcels(count):
    priorities = ["High", "Medium", "Low"]
    return [
        {
            "id": f"P{i}",
            "weight": random.randint(1, 10),
            "value": random.randint(10, 200),
            "deadline_hours": random.randint(1, 48),
            "priority": random.choice(priorities),
            "location": f"L{i}"
        }
        for i in range(count)
    ]

def make_complete_graph(count):
    graph = {f"L{i}": {} for i in range(count)}
    for i in range(count):
        for j in range(i + 1, count):
            weight = random.randint(1, 20)
            graph[f"L{i}"][f"L{j}"] = weight
            graph[f"L{j}"][f"L{i}"] = weight
    return graph

def timed(function):
    start = time.perf_counter()
    function()
    return time.perf_counter() - start


def main():
    random.seed(42)
    sizes = [10, 25, 50, 100, 200]
    rows = []

    for size in sizes:
        parcels = make_parcels(size)
        capacity = max(20, size * 2)
        graph_size = min(size, 30)
        graph = make_complete_graph(graph_size)

        sort_time = timed(lambda: merge_sort_parcels(parcels))
        knapsack_time = timed(lambda: knapsack_01(parcels, capacity))
        dijkstra_time = timed(lambda: all_pairs_shortest_paths(graph))

        distances, _ = all_pairs_shortest_paths(graph)
        tsp_time = timed(lambda: nearest_neighbor_tsp(distances, "L0"))

        rows.append({
            "input_size": size,
            "sorting_seconds": sort_time,
            "knapsack_seconds": knapsack_time,
            "dijkstra_all_sources_seconds": dijkstra_time,
            "nearest_neighbor_seconds": tsp_time
        })
        print(f"Tested input size {size}")

    output_dir = ROOT / "results"
    output_dir.mkdir(exist_ok=True)
    csv_path = output_dir / "runtime_results.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    labels = ["Merge Sort", "0/1 Knapsack", "Dijkstra (all sources)", "Nearest Neighbor TSP"]
    columns = [
        "sorting_seconds",
        "knapsack_seconds",
        "dijkstra_all_sources_seconds",
        "nearest_neighbor_seconds"
    ]

    plt.figure(figsize=(10, 6))
    for label, column in zip(labels, columns):
        plt.plot(sizes, [row[column] for row in rows], marker="o", label=label)

    plt.xlabel("Parcel / graph input size")
    plt.ylabel("Execution time (seconds)")
    plt.title("Mini-Courier Planner - Runtime Comparison")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    chart_path = output_dir / "runtime_comparison.png"
    plt.savefig(chart_path, dpi=150)
    plt.close()

    print(f"\nSaved benchmark data: {csv_path}")
    print(f"Saved runtime chart: {chart_path}")


if __name__ == "__main__":
    main()
