# Mini-Courier Planner

A Python DAA capstone prototype that combines sorting, dynamic programming,
shortest-path graph algorithms, and a TSP approximation.

## Features

- Merge Sort: sorts parcels by priority (High, Medium, Low), then earliest deadline.
- 0/1 Knapsack: selects the maximum-value parcel subset within vehicle capacity.
- Dijkstra: calculates shortest road distances.
- Nearest Neighbor TSP: approximates a round-trip route across selected delivery locations.
- Performance testing: records execution time and creates a runtime chart.
- Unit tests for the algorithm implementations.

## Requirements

- Python 3.10 or newer recommended.
- Matplotlib for performance charts.

## Setup

Open a terminal in the project root:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the courier planner

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run performance benchmarks

```bash
python performance/benchmark.py
```

The benchmark writes `results/runtime_results.csv` and
`results/runtime_comparison.png`.

## Algorithm complexity

| Algorithm | Time complexity | Space complexity |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(nW) | O(nW) |
| Dijkstra with binary heap | O((V + E) log V) | O(V + E) |
| Nearest Neighbor TSP | O(k²) | O(k) |

Here, n is the number of parcels, W is the integer capacity, V is the number
of graph vertices, E is the number of roads, and k is the number of stops
including the depot.

## Important modelling assumptions

- Road distances are positive and roads are bidirectional.
- Parcel weights are positive integers because the DP table uses integer capacity units (kg).
- Parcel `value` is a priority/importance score used by Knapsack; it is not money.
- The route visits the unique destinations of selected parcels and returns to the depot.
- Dijkstra provides shortest road distances; Nearest Neighbor is a heuristic and does not guarantee the globally shortest TSP tour.
- Runtime results depend on computer hardware and should be generated on the machine used for submission.
