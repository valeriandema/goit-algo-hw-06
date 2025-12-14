"""
Моделювання соціальної мережі за допомогою NetworkX
Створює граф соціальних зв'язків між користувачами
"""

import matplotlib.pyplot as plt
import networkx as nx

from graph_factory import GraphFactory


def visualize_graph(G):
    """
    Візуалізує граф соціальної мережі
    """
    plt.figure(figsize=(14, 10))

    # Визначаємо позиції вершин для кращої візуалізації
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

    # Отримуємо кольори ребер залежно від типу зв'язку
    edge_colors = []
    for u, v, data in G.edges(data=True):
        connection_type = data.get("connection_type", "Інша")
        if connection_type == "Друзі":
            edge_colors.append("blue")
        elif connection_type == "Родина":
            edge_colors.append("red")
        elif connection_type == "Колеги":
            edge_colors.append("green")
        elif connection_type == "Знайомі":
            edge_colors.append("orange")
        else:
            edge_colors.append("gray")

    # Малюємо граф
    nx.draw_networkx_nodes(G, pos, node_color="lightblue", node_size=1500, alpha=0.9)
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2.5, alpha=0.6)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight="bold")

    plt.title(
        "Соціальна мережа користувачів",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    plt.axis("off")
    plt.tight_layout()
    plt.savefig("social_network.png", dpi=300, bbox_inches="tight")
    print("Граф збережено у файл 'social_network.png'")
    plt.show()


def analyze_characteristics(G):
    """
    Проводить аналіз основних характеристик графа
    Повертає словник з результатами аналізу
    """
    analysis = {}

    # Базова інформація
    analysis["num_vertices"] = G.number_of_nodes()
    analysis["num_edges"] = G.number_of_edges()

    # Ступені вершин
    degrees = dict(G.degree())
    analysis["vertex_degrees"] = degrees
    analysis["avg_degree"] = sum(degrees.values()) / len(degrees)
    analysis["max_degree"] = max(degrees.values())
    analysis["min_degree"] = min(degrees.values())

    # Вершини з найбільшим ступенем (хаби)
    max_degree = analysis["max_degree"]
    analysis["hubs"] = [v for v, d in degrees.items() if d == max_degree]

    # Діаметр та радіус графа
    if nx.is_connected(G):
        analysis["diameter"] = nx.diameter(G)
        analysis["radius"] = nx.radius(G)
        analysis["avg_path_length"] = nx.average_shortest_path_length(G)
    else:
        analysis["diameter"] = "Граф не зв'язаний"
        analysis["radius"] = "Граф не зв'язаний"
        analysis["avg_path_length"] = "Граф не зв'язаний"

    # Коефіцієнт кластеризації
    analysis["avg_clustering"] = nx.average_clustering(G)

    # Щільність графа
    analysis["density"] = nx.density(G)

    return analysis


def print_analysis(analysis):
    """
    Виводить результати аналізу у консоль
    """
    print("\n" + "=" * 60)
    print("АНАЛІЗ СОЦІАЛЬНОЇ МЕРЕЖІ")
    print("=" * 60)
    print(f"\nКількість вершин (користувачів): {analysis['num_vertices']}")
    print(f"Кількість ребер (зв'язків): {analysis['num_edges']}")
    print(f"\nСередній ступінь вершин: {analysis['avg_degree']:.2f}")
    print(f"Мінімальний ступінь: {analysis['min_degree']}")
    print(f"Максимальний ступінь: {analysis['max_degree']}")
    print(f"\nХаби (найбільш з'єднані користувачі): {', '.join(analysis['hubs'])}")

    if isinstance(analysis["diameter"], (int, float)):
        print(f"\nДіаметр графа: {analysis['diameter']}")
        print(f"Радіус графа: {analysis['radius']}")
        print(f"Середня довжина шляху: {analysis['avg_path_length']:.2f}")

    print(f"\nСередній коефіцієнт кластеризації: {analysis['avg_clustering']:.3f}")
    print(f"Щільність графа: {analysis['density']:.3f}")

    print("\nСтупені вершин:")
    for vertex, degree in sorted(analysis["vertex_degrees"].items()):
        print(f"  {vertex}: {degree}")

    print("=" * 60 + "\n")


def generate_readme_analysis(analysis):
    """
    Генерує текст аналізу у форматі Markdown для README
    """
    markdown = f"""# Аналіз соціальної мережі

## Основні характеристики графа

### Базові параметри
- **Кількість вершин (користувачів)**: {analysis["num_vertices"]}
- **Кількість ребер (зв'язків)**: {analysis["num_edges"]}
- **Щільність графа**: {analysis["density"]:.3f}

### Аналіз ступенів вершин
- **Середній ступінь**: {analysis["avg_degree"]:.2f}
- **Мінімальний ступінь**: {analysis["min_degree"]}
- **Максимальний ступінь**: {analysis["max_degree"]}
- **Хаби (найбільш з'єднані користувачі)**: {", ".join(analysis["hubs"])}

### Структурні характеристики
"""

    if isinstance(analysis["diameter"], (int, float)):
        markdown += f"""- **Діаметр графа**: {analysis["diameter"]}
- **Радіус графа**: {analysis["radius"]}
- **Середня довжина шляху**: {analysis["avg_path_length"]:.2f}
"""
    else:
        markdown += "- Граф не є повністю зв'язаним\n"

    clustering_coef = analysis["avg_clustering"]
    markdown += f"- **Середній коефіцієнт кластеризації**: {clustering_coef:.3f}\n"

    markdown += """
## Детальний розподіл ступенів вершин

| Користувач | Ступінь |
|------------|---------|
"""

    for vertex, degree in sorted(analysis["vertex_degrees"].items()):
        markdown += f"| {vertex} | {degree} |\n"

    markdown += """
## Висновки

Соціальна мережа представлена графом з """

    num_vertices = analysis["num_vertices"]
    num_edges = analysis["num_edges"]
    markdown += f"{num_vertices} користувачами та {num_edges} зв'язками. "

    if len(analysis["hubs"]) > 0:
        hubs_text = ", ".join(analysis["hubs"])
        markdown += (
            f"Найбільш соціально активними користувачами "
            f"є {hubs_text}, які мають найбільшу кількість "
            f"зв'язків. "
        )

    avg_degree = analysis["avg_degree"]
    markdown += f"Середній ступінь вершин становить {avg_degree:.2f}, що вказує на "

    if analysis["avg_degree"] < 2:
        markdown += "розрізнену соціальну мережу з обмеженими зв'язками."
    elif analysis["avg_degree"] < 3:
        markdown += "помірну соціальну активність та зв'язаність."
    else:
        markdown += "високу соціальну активність та добре розвинену мережу."

    return markdown


def main():
    # Створюємо граф
    G = GraphFactory.create_social_network()

    # Візуалізуємо граф
    visualize_graph(G)

    # Проводимо аналіз
    analysis = analyze_characteristics(G)

    # Виводимо результати
    print_analysis(analysis)

    # Генеруємо та зберігаємо README
    readme_content = generate_readme_analysis(analysis)
    with open("README_assignment1.md", "w", encoding="utf-8") as f:
        f.write(readme_content)


if __name__ == "__main__":
    main()
