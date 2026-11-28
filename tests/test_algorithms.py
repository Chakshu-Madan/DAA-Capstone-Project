import unittest
from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbor_tsp

class TestCourierAlgorithms(unittest.TestCase):

    def setUp(self):
        self.parcels = [
            {"id": "P1", "weight": 4, "value": 10, "deadline_hours": 5, "priority": "Medium", "location": "A"},
            {"id": "P2", "weight": 3, "value": 8, "deadline_hours": 2, "priority": "High", "location": "B"},
            {"id": "P3", "weight": 5, "value": 12, "deadline_hours": 1, "priority": "High", "location": "C"}
        ]

    def test_merge_sort(self):
        result = merge_sort_parcels(self.parcels)
        self.assertEqual([p["id"] for p in result], ["P3", "P2", "P1"])

    def test_knapsack(self):
        selected, value, weight, table = knapsack_01(self.parcels, 8)
        self.assertLessEqual(weight, 8)
        self.assertEqual(value, 20)

    def test_dijkstra(self):
        graph = {"A": {"B": 2, "C": 8}, "B": {"A": 2, "C": 3}, "C": {"A": 8, "B": 3}}
        distances, previous = dijkstra(graph, "A")
        self.assertEqual(distances["C"], 5)
        self.assertEqual(reconstruct_path(previous, "A", "C"), ["A", "B", "C"])

    def test_nearest_neighbor(self):
        matrix = {
            "A": {"A": 0, "B": 2, "C": 5},
            "B": {"A": 2, "B": 0, "C": 3},
            "C": {"A": 5, "B": 3, "C": 0}
        }
        route, distance = nearest_neighbor_tsp(matrix, "A")
        self.assertEqual(route[0], "A")
        self.assertEqual(route[-1], "A")
        self.assertEqual(distance, 10)


if __name__ == "__main__":
    unittest.main()
