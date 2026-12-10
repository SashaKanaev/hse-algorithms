from heapq import heappop, heappush
from itertools import count
from math import inf


def dijkstra(graph, start):
    distances = dict.fromkeys(graph, inf)
    for neighbors in graph.values():
        for neighbor, weight in neighbors:
            if weight < 0:
                raise ValueError('negative edge weight')
            distances.setdefault(neighbor, inf)
    if start not in distances:
        raise ValueError('unknown start vertex')

    distances[start] = 0
    counter = count()
    heap = [(0, next(counter), start)]
    while heap:
        distance, _, vertex = heappop(heap)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph.get(vertex, []):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(counter), neighbor))
    return distances
