"""
Реалізація алгоритму Дейкстри для знаходження найкоротшого шляху в графі
"""

from graph_factory import GraphFactory


def convert_to_weighted_dict(nx_graph):
    """
    Конвертує NetworkX граф у словник з вагами ребер
    Ваги залежать від типу зв'язку: Друзі=1, Родина=1, Колеги=2, Знайомі=3
    """
    weighted_graph = {}

    for node in nx_graph.nodes():
        weighted_graph[node] = {}

    for u, v, data in nx_graph.edges(data=True):
        connection_type = data.get("connection_type", "Знайомі")

        # Призначаємо ваги залежно від типу зв'язку
        if connection_type == "Друзі":
            weight = 2
        elif connection_type == "Родина":
            weight = 1
        elif connection_type == "Колеги":
            weight = 3
        else:  # Знайомі
            weight = 4

        weighted_graph[u][v] = weight
        weighted_graph[v][u] = weight

    return weighted_graph


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших відстаней від початкової вершини
    """
    distances = {vertex: float("infinity") for vertex in graph}
    distances[start] = 0
    unvisited = set(graph.keys())

    while unvisited:
        # Знаходимо вершину з мінімальною відстанню серед невідвіданих
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        # Якщо найкоротша відстань - нескінченність, то досягнуто всіх доступних вершин
        if distances[current_vertex] == float("infinity"):
            break

        # Оновлюємо відстані до сусідів
        for neighbor, weight in graph[current_vertex].items():
            if neighbor in unvisited:
                distance = distances[current_vertex] + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance

        unvisited.remove(current_vertex)

    return distances


def find_all_shortest_paths(graph):
    """
    Знаходить найкоротші шляхи між всіма парами вершин
    """
    all_paths = {}
    vertices = list(graph.keys())

    for start in vertices:
        distances = dijkstra(graph, start)
        all_paths[start] = distances

    return all_paths


def print_shortest_paths_summary(all_paths):
    """
    Виводить короткий опис найкоротших шляхів між всіма вершинами
    """
    print("\n" + "=" * 60)
    print("НАЙКОРОТШІ ШЛЯХИ МІЖ ВСІМА ВЕРШИНАМИ (Алгоритм Дейкстри)")
    print("=" * 60)

    vertices = sorted(all_paths.keys())
    total_pairs = len(vertices) * (len(vertices) - 1) // 2
    min_distance = float("infinity")
    max_distance = 0

    for i, start in enumerate(vertices):
        for end in vertices[i + 1 :]:
            distance = all_paths[start][end]
            if distance != float("infinity"):
                min_distance = min(min_distance, distance)
                max_distance = max(max_distance, distance)

    print(f"\nКількість вершин: {len(vertices)}")
    print(f"Всього пар вершин: {total_pairs}")
    if min_distance != float("infinity"):
        print(f"Мінімальна відстань між вершинами: {min_distance}")
        print(f"Максимальна відстань між вершинами: {max_distance}")


def main():
    """
    Головна функція для демонстрації роботи алгоритму Дейкстри
    """
    # Створюємо граф соціальної мережі
    nx_graph = GraphFactory.create_social_network()

    # Конвертуємо у формат з вагами
    weighted_graph = convert_to_weighted_dict(nx_graph)

    # Знаходимо найкоротші шляхи між всіма вершинами
    all_paths = find_all_shortest_paths(weighted_graph)

    # Виводимо короткий опис результатів
    print_shortest_paths_summary(all_paths)

    # Демонстрація: знаходимо шлях між двома конкретними вершинами
    print("\n" + "=" * 60)
    print("ПРИКЛАД: Найкоротший шлях між 'Анна' та 'Софія'")
    print("=" * 60)
    start_vertex = "Анна"
    end_vertex = "Софія"
    distance = all_paths[start_vertex][end_vertex]
    print(f"Відстань від '{start_vertex}' до '{end_vertex}': {distance}")


if __name__ == "__main__":
    main()
