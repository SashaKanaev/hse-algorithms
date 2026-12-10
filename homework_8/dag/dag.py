def analyze_graph(graph):
    vertices = dict.fromkeys(graph)
    for neighbors in graph.values():
        for neighbor in neighbors:
            vertices.setdefault(neighbor)

    colors = dict.fromkeys(vertices, 0)
    order = []
    for vertex in vertices:
        if colors[vertex] != 0:
            continue
        colors[vertex] = 1
        path = [vertex]
        positions = {vertex: 0}
        stack = [iter(graph.get(vertex, []))]

        while stack:
            try:
                neighbor = next(stack[-1])
            except StopIteration:
                current = path.pop()
                stack.pop()
                del positions[current]
                colors[current] = 2
                order.append(current)
                continue

            if colors[neighbor] == 1:
                return path[positions[neighbor]:] + [neighbor], None
            if colors[neighbor] == 0:
                colors[neighbor] = 1
                positions[neighbor] = len(path)
                path.append(neighbor)
                stack.append(iter(graph.get(neighbor, [])))

    return None, order[::-1]
