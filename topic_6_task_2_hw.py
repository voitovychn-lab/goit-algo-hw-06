import networkx as nx

G = nx.Graph()

G.add_nodes_from([
    "Nazar", "Oksana", "Ihor", "Andrii", "Maria",
    "Sofia", "Petro", "Olena", "Taras", "Yulia"
])

G.add_edges_from([
    ("Nazar", "Oksana"),
    ("Nazar", "Ihor"),
    ("Nazar", "Andrii"),

    ("Oksana", "Maria"),
    ("Oksana", "Sofia"),

    ("Ihor", "Maria"),
    ("Ihor", "Petro"),

    ("Andrii", "Sofia"),
    ("Andrii", "Taras"),

    ("Maria", "Olena"),

    ("Sofia", "Yulia"),

    ("Petro", "Taras"),

    ("Olena", "Yulia"),

    ("Taras", "Yulia")
])

# 1.DFS (рекурсивний)

def dfs(graph, start, goal, visited=None, path=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []

    visited.add(start)
    path.append(start)

    if start == goal:
        return path

    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            res = dfs(graph, neighbor, goal, visited, path.copy())
            if res is not None:
                return res

    return None

# 2. BFS (ітеративний)

from collections import deque

def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        vertex = path[-1]

        if vertex == goal:
            return path

        if vertex not in visited:
            visited.add(vertex)

            for neighbor in graph.neighbors(vertex):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None

# 3. Порівнюємо шляхи DFS і BFS

start = "Yulia"
goal = "Maria"

dfs_path = dfs(G, start, goal)
bfs_path = bfs(G, start, goal)

print("\nШЛЯХ DFS:")
print(" → ".join(dfs_path))

print("\nШЛЯХ BFS:")
print(" → ".join(bfs_path))
