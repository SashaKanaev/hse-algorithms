from random import Random

import pytest

from homework_8.dag.dag import analyze_graph


def check_order(graph, order):
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)
    assert set(order) == vertices
    assert len(order) == len(vertices)
    positions = {v: i for i, v in enumerate(order)}
    for v, neighbors in graph.items():
        for u in neighbors:
            assert positions[v] < positions[u]


def check_cycle(graph, cycle):
    assert len(cycle) >= 2 and cycle[0] == cycle[-1]
    assert len(set(cycle[:-1])) == len(cycle) - 1
    for v, u in zip(cycle, cycle[1:]):
        assert u in graph.get(v, [])


@pytest.mark.parametrize('graph', [
    {}, {0: []}, {0: [], 1: []}, {0: [1]},
    {0: [1, 2], 1: [3], 2: [3], 3: []},
    {0: [1, 1], 1: [], 2: [1], 3: []},
    {None: [0], 0: []},
])
def test_dag(graph):
    original = {v: edges.copy() for v, edges in graph.items()}
    cycle, order = analyze_graph(graph)
    assert cycle is None
    check_order(graph, order)
    assert graph == original


@pytest.mark.parametrize('graph', [
    {0: [0]}, {0: [1], 1: [0]},
    {0: [1], 1: [2], 2: [3], 3: [1]},
    {0: [1], 1: [], 2: [3], 3: [2]},
    {0: [1, 2], 1: [0], 2: [0]},
])
def test_cycle(graph):
    cycle, order = analyze_graph(graph)
    assert order is None
    check_cycle(graph, cycle)


def test_long_chain():
    graph = {i: [i + 1] for i in range(5000)}
    cycle, order = analyze_graph(graph)
    assert cycle is None
    assert order == list(range(5001))
    graph[5000] = [4999]
    cycle, order = analyze_graph(graph)
    assert order is None
    check_cycle(graph, cycle)


def test_random_cases():
    rng = Random(13)
    for n in range(2, 30):
        graph = {i: [j for j in range(i + 1, n) if rng.random() < 0.2]
                 for i in range(n)}
        cycle, order = analyze_graph(graph)
        assert cycle is None
        check_order(graph, order)
        graph[0].append(n - 1)
        graph[n - 1].append(0)
        cycle, order = analyze_graph(graph)
        assert order is None
        check_cycle(graph, cycle)
