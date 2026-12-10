def connected_components(graph):
    adjacency = {vertex: [] for vertex in graph}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            adjacency[vertex].append(neighbor)
            adjacency.setdefault(neighbor, []).append(vertex)

    visited = set()
    components = []
    for vertex in adjacency:
        if vertex in visited:
            continue
        component = []
        stack = [vertex]
        visited.add(vertex)
        while stack:
            current = stack.pop()
            component.append(current)
            for neighbor in adjacency[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        components.append(component)
    return components
