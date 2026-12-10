from random import Random

import pytest

from homework_8.graph.graph import connected_components


@pytest.mark.parametrize('graph, expected', [
    ({}, []),
    ({0: []}, [{0}]),
    ({0: [], 1: [], 2: []}, [{0}, {1}, {2}]),
    ({0: [1], 1: [0, 2], 2: [1]}, [{0, 1, 2}]),
    ({0: [1], 1: [0], 2: [3], 3: [2], 4: []}, [{0, 1}, {2, 3}, {4}]),
    ({0: [0, 1, 1], 1: [0, 0]}, [{0, 1}]),
    ({0: [1, 2], 1: [0, 2], 2: [0, 1]}, [{0, 1, 2}]),
    ({'b': [], 'a': ['b', 'c']}, [{'a', 'b', 'c'}]),
])
def test_known_cases(graph, expected):
    original = {v: edges.copy() for v, edges in graph.items()}
    result = connected_components(graph)
    assert {frozenset(c) for c in result} == {frozenset(c) for c in expected}
    assert sum(map(len, result)) == sum(map(len, expected))
    assert graph == original


def test_long_chain():
    graph = {i: [i + 1] for i in range(5000)}
    assert set(connected_components(graph)[0]) == set(range(5001))


def test_random_cases():
    rng = Random(13)
    for n in range(1, 30):
        graph = {i: [] for i in range(n)}
        groups = [{i} for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.08:
                    graph[i].append(j)
                    graph[j].append(i)
                    a = next(g for g in groups if i in g)
                    b = next(g for g in groups if j in g)
                    if a is not b:
                        a.update(b)
                        groups.remove(b)
        result = connected_components(graph)
        assert {frozenset(c) for c in result} == {frozenset(c) for c in groups}
        assert sum(map(len, result)) == n
