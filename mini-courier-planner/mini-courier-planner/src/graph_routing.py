import heapq


class DeliveryGraph:
    def __init__(self, adjacency):
        self.adj = adjacency

    def dijkstra(self, start):
        distances = {node: float("inf") for node in self.adj}
        previous = {node: None for node in self.adj}
        distances[start] = 0
        heap = [(0, start)]

        while heap:
            current_distance, node = heapq.heappop(heap)
            if current_distance > distances[node]:
                continue

            for neighbor, edge_distance in self.adj[node]:
                new_distance = current_distance + edge_distance
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = node
                    heapq.heappush(heap, (new_distance, neighbor))

        return distances, previous

    @staticmethod
    def build_path(previous, target):
        path = []
        current = target
        while current is not None:
            path.append(current)
            current = previous[current]
        return list(reversed(path))


def nearest_neighbor_tsp(stops, distance_matrix, depot=0):
    """Greedy delivery order using shortest-path distances between stops."""
    unvisited = set(stops)
    unvisited.discard(depot)
    route = [depot]
    current = depot

    while unvisited:
        next_stop = min(unvisited, key=lambda stop: distance_matrix[current][stop])
        route.append(next_stop)
        unvisited.remove(next_stop)
        current = next_stop

    route.append(depot)
    return route
