import networkx as nx

G = nx.Graph()

G.add_weighted_edges_from([
    ("Nazar", "Oksana", 2),
    ("Nazar", "Ihor", 3),
    ("Nazar", "Andrii", 4),

    ("Oksana", "Maria", 1),
    ("Oksana", "Sofia", 2),

    ("Ihor", "Maria", 1),
    ("Ihor", "Petro", 3),

    ("Andrii", "Sofia", 2),
    ("Andrii", "Taras", 3),

    ("Maria", "Olena", 1),

    ("Sofia", "Yulia", 2),

    ("Petro", "Taras", 2),

    ("Olena", "Yulia", 2),

    ("Taras", "Yulia", 3)
])


# 1. Реалізація алгоритму Дейкстри 

def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph.nodes()}
    distances[start] = 0

    visited = set()

    while len(visited) < len(graph.nodes()):
        current = None
        current_distance = float("inf")

        for node in graph.nodes():
            if node not in visited and distances[node] < current_distance:
                current = node
                current_distance = distances[node]

        if current is None:
            break

        visited.add(current)

        for neighbor in graph[current]:
            weight = graph[current][neighbor]["weight"]
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    return distances

# 3. Запуск алгоритму Дейкстри

result = dijkstra(G, "Nazar")

print("Найкоротші відстані від Nazar:")
for node, dist in result.items():
    print(f"{node}: {dist}")
