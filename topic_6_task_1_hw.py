import networkx as nx
import matplotlib.pyplot as plt

# 1. Створюємо порожній граф (соціальна мережа)
G = nx.Graph()

# 2. Додаємо людей (вузли)
G.add_nodes_from([
    "Nazar",
    "Oksana",
    "Ihor",
    "Andrii",
    "Maria",
    "Sofia",
    "Petro",
    "Olena",
    "Taras",
    "Yulia"
])

# 3. Додаємо дружбу (ребра)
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

# 4. Аналіз графа
print("Вузли графа:", list(G.nodes()))
print("Ребра графа:", list(G.edges()))
print()

print("КІЛЬКІСТЬ ВУЗЛІВ:", G.number_of_nodes())
print("КІЛЬКІСТЬ РЕБЕР:", G.number_of_edges())
print()

print("СТУПІНЬ КОЖНОЇ ВЕРШИНИ:")
for node, degree in G.degree():
    print(f"{node}: {degree}")
print()

# 5. Візуалізація графа
plt.figure(figsize=(8, 6))

pos = nx.spring_layout(G, seed=42)  

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1200,
    font_size=10,
    font_weight="bold"
)

plt.title("Соціальна мережа друзів")
plt.tight_layout()
plt.show()