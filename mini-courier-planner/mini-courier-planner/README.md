# Mini-Courier Planner

A Python capstone prototype for parcel prioritization, capacity-optimal packing, shortest-path calculation, and delivery-tour planning.

## Algorithms
- **Merge Sort:** stable sorting by priority tier, deadline, and parcel value.
- **0/1 Knapsack Dynamic Programming:** chooses the highest-value parcel subset within the vehicle's weight capacity.
- **Dijkstra's Algorithm:** calculates shortest road distances and reconstructs paths.
- **Nearest-Neighbor TSP Approximation:** creates a delivery tour from the depot and returns to it.
- **Performance Benchmarking:** measures the runtime of the main algorithm stages at different input sizes.

## Project structure
```text
mini-courier-planner/
├── data/
│   └── sample_dataset.json
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── sorting.py
│   ├── knapsack_dp.py
│   ├── graph_routing.py
│   ├── benchmark.py
│   └── main.py
└── README.md
```

## Requirements
- Python 3.9 or newer
- No external Python packages are required.

## Run the project
Open a terminal in the `mini-courier-planner` folder and run:

```bash
python -m src.main
```

On some Windows installations, use:

```bash
py -m src.main
```

## Sample dataset
The included dataset contains six sample parcels, a 25 kg vehicle capacity, and a six-node weighted road graph. You can edit `data/sample_dataset.json` to test other parcels and road networks.

## Complexity
| Algorithm | Time complexity | Space complexity |
|---|---:|---:|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(n × W) | O(n × W) |
| Dijkstra (binary heap) | O((V + E) log V) | O(V + E) |
| Nearest-Neighbor TSP | O(k²) | O(k²) |

## Notes
This is an educational prototype. Road distances are sample graph data, not live navigation distances. The Nearest-Neighbor method is an approximation and does not guarantee the globally shortest tour.
