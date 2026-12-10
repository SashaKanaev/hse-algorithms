from math import inf
from random import Random

import pytest

from homework_8.dijkstra.dijkstra import dijkstra


@pytest.mark.parametrize('graph, start, expected', [
    ({0: []}, 0, {0: 0}),
    ({0: [], 1: []}, 0, {0: 0, 1: inf}),
    ({0: [(1, 4)]}, 0, {0: 0, 1: 4}),
    ({0: [(1, 4)]}, 1, {0: inf, 1: 0}),
    ({0: [(1, 7), (2, 2)], 2: [(1, 1)], 1: [(3, 2)]}, 0, {0: 0, 1: 3, 2: 2, 3: 5}),
    ({0: [(0, 0), (1, 5), (1, 0)], 1: [(0, 0)]}, 0, {0: 0, 1: 0}),
    ({0: [('a', 1), (2, 1)], 'a': [(2, 0)]}, 0, {0: 0, 'a': 1, 2: 1}),
    ({0: [(1, 0.5)], 1: [(0, 0.5)]}, 0, {0: 0, 1: 0.5}),
])
def test_known_cases(graph, start, expected):
    original = {v: edges.copy() for v, edges in graph.items()}
    assert dijkstra(graph, start) == expected
    assert graph == original


@pytest.mark.parametrize('graph, start', [
    ({}, 0), ({0: []}, 1), ({0: [(1, -1)]}, 0),
    ({0: [], 1: [(2, -1)]}, 0),
])
def test_invalid_input(graph, start):
    with pytest.raises(ValueError):
        dijkstra(graph, start)


def test_random_cases():
    rng = Random(13)
    for n in range(1, 25):
        graph = {i: [(j, rng.randint(0, 15)) for j in range(n)
                     if rng.random() < 0.2] for i in range(n)}
        expected = dict.fromkeys(graph, inf)
        expected[0] = 0
        for _ in range(n - 1):
            for v, edges in graph.items():
                for u, weight in edges:
                    expected[u] = min(expected[u], expected[v] + weight)
        assert dijkstra(graph, 0) == expected
