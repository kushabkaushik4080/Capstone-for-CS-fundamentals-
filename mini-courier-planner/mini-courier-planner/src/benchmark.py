import random
import time
from src.sorting import merge_sort_parcels
from src.knapsack_dp import solve_knapsack_dp
from src.models import Parcel
from src.graph_routing import DeliveryGraph, nearest_neighbor_tsp


def run_benchmarks():
    print("\nPHASE 4: PERFORMANCE BENCHMARKS")
    print("Parcels | Sort (ms) | Knapsack (ms) | Route (ms) | Total (ms)")
    for count in (10, 50, 150, 300, 600):
        parcels = [
            Parcel(f"B{i}", random.randint(1, 3), random.randint(1, 24),
                   random.randint(1, 10), random.randint(20, 100),
                   random.randint(1, 7))
            for i in range(count)
        ]
        capacity = max(25, count * 3)

        start = time.perf_counter()
        sorted_parcels = merge_sort_parcels(parcels)
        sort_time = time.perf_counter() - start

        start = time.perf_counter()
        solve_knapsack_dp(sorted_parcels, capacity)
        knapsack_time = time.perf_counter() - start

        graph = DeliveryGraph({
            0: [(1, 4.5), (3, 6.0)],
            1: [(0, 4.5), (2, 3.2), (5, 2.8)],
            2: [(1, 3.2), (5, 2.1), (4, 4.0)],
            3: [(0, 6.0), (4, 5.5)],
            4: [(3, 5.5), (2, 4.0)],
            5: [(1, 2.8), (2, 2.1)],
        })
        start = time.perf_counter()
        all_distances = {node: graph.dijkstra(node)[0] for node in graph.adj}
        stops = [0, 2, 4, 5]
        nearest_neighbor_tsp(stops, all_distances)
        route_time = time.perf_counter() - start

        total = sort_time + knapsack_time + route_time
        print(f"{count:7} | {sort_time*1000:9.3f} | {knapsack_time*1000:13.3f} | "
              f"{route_time*1000:9.3f} | {total*1000:9.3f}")
