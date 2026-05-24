"""
Task 3: Dijkstra's algorithm for finding shortest paths in a weighted graph
using a binary heap (heapq).
"""

import heapq


def dijkstra(graph: dict, start: str) -> dict:
    """
    Find shortest paths from `start` to all other vertices.

    :param graph: adjacency dict  {vertex: [(neighbour, weight), ...]}
    :param start: starting vertex
    :return: dict of {vertex: shortest_distance}
    """
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0

    # Min-heap: (distance, vertex)
    heap = [(0, start)]

    while heap:
        current_dist, current_vertex = heapq.heappop(heap)

        # Skip stale entries
        if current_dist > distances[current_vertex]:
            continue

        for neighbour, weight in graph[current_vertex]:
            new_dist = current_dist + weight
            if new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))

    return distances


if __name__ == "__main__":
    # Example weighted directed graph
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 5), ("D", 10)],
        "C": [("E", 3)],
        "D": [("F", 11)],
        "E": [("B", 4), ("D", 4), ("F", 5)],
        "F": [],
    }

    start_vertex = "A"
    result = dijkstra(graph, start_vertex)

    print(f"Shortest distances from vertex '{start_vertex}':")
    for vertex, dist in sorted(result.items()):
        print(f"  {start_vertex} -> {vertex}: {dist}")
