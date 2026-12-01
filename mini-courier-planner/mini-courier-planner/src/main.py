import json
from pathlib import Path
from src.models import Parcel
from src.sorting import merge_sort_parcels
from src.knapsack_dp import solve_knapsack_dp
from src.graph_routing import DeliveryGraph, nearest_neighbor_tsp
from src.benchmark import run_benchmarks


def main():
    project_root = Path(__file__).resolve().parents[1]
    dataset_path = project_root / "data" / "sample_dataset.json"

    with dataset_path.open(encoding="utf-8") as file:
        dataset = json.load(file)

    parcels = [Parcel.from_dict(item) for item in dataset["parcels"]]
    capacity = dataset["vehicle_capacity"]
    graph = DeliveryGraph({
        int(node): [(int(neighbor), float(distance)) for neighbor, distance in edges]
        for node, edges in dataset["road_graph"].items()
    })

    print("=== MINI-COURIER PLANNER ===")
    print("\nPHASE 1 & 2: PARCEL PRIORITIZATION (MERGE SORT)")
    sorted_parcels = merge_sort_parcels(parcels)
    for parcel in sorted_parcels:
        print(f"{parcel.parcel_id} | Tier: {parcel.priority_tier} | "
              f"Deadline: {parcel.deadline_hours}h | Weight: {parcel.weight}kg | "
              f"Value: {parcel.value} | Destination: Node {parcel.destination_id}")

    print(f"\nOPTIMAL BOX FILLING (0/1 KNAPSACK, CAPACITY = {capacity}kg)")
    selected, maximum_value = solve_knapsack_dp(sorted_parcels, capacity)
    total_weight = sum(parcel.weight for parcel in selected)
    for parcel in selected:
        print(f"[Selected] {parcel.parcel_id} -> Node {parcel.destination_id} "
              f"({parcel.weight}kg, value={parcel.value})")
    print(f"Total weight: {total_weight}/{capacity}kg")
    print(f"Total value: {maximum_value}")

    print("\nPHASE 3: DIJKSTRA SHORTEST PATHS")
    destinations = sorted({parcel.destination_id for parcel in selected})
    relevant_stops = sorted(set(destinations + [0]))
    distance_matrix = {}
    predecessor_maps = {}

    for start in relevant_stops:
        distances, previous = graph.dijkstra(start)
        distance_matrix[start] = distances
        predecessor_maps[start] = previous

    for destination in destinations:
        distance = distance_matrix[0][destination]
        path = graph.build_path(predecessor_maps[0], destination)
        print(f"Depot -> Node {destination}: {distance:.1f} km | Path: {path}")

    print("\nNEAREST-NEIGHBOR DELIVERY TOUR")
    route = nearest_neighbor_tsp(relevant_stops, distance_matrix, depot=0)
    print("Ordered stops:", " -> ".join(map(str, route)))

    total_distance = 0
    expanded_path = []
    for index in range(len(route) - 1):
        start, end = route[index], route[index + 1]
        total_distance += distance_matrix[start][end]
        leg_path = graph.build_path(predecessor_maps[start], end)
        if expanded_path:
            expanded_path.extend(leg_path[1:])
        else:
            expanded_path.extend(leg_path)

    print("Expanded road path:", expanded_path)
    print(f"Total tour distance: {total_distance:.1f} km")

    run_benchmarks()


if __name__ == "__main__":
    main()
