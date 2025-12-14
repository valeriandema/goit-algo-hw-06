from collections import deque

from graph_factory import GraphFactory


def dfs_path(graph, start, end, path=None, visited=None):
    """Знаходить шлях між двома вершинами за допомогою DFS"""
    if path is None:
        path = []
    if visited is None:
        visited = set()

    path = path + [start]
    visited.add(start)

    if start == end:
        return path

    for neighbor in graph[start]:
        if neighbor not in visited:
            result = dfs_path(graph, neighbor, end, path, visited)
            if result:
                return result

    return None


def bfs_path(graph, start, end):
    """Знаходить шлях між двома вершинами за допомогою BFS"""
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        vertex, path = queue.popleft()

        if vertex == end:
            return path

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None


def compare_algorithms(graph, start, end):
    """Порівнює результати DFS та BFS для знаходження шляху"""
    dfs_result = dfs_path(graph, start, end)
    bfs_result = bfs_path(graph, start, end)

    print(f"\nШлях від '{start}' до '{end}':")
    print(f"DFS: {dfs_result if dfs_result else 'Шлях не знайдено'}")
    print(f"BFS: {bfs_result if bfs_result else 'Шлях не знайдено'}")

    if dfs_result and bfs_result:
        print(f"\nДовжина шляху DFS: {len(dfs_result) - 1}")
        print(f"Довжина шляху BFS: {len(bfs_result) - 1}")

        if len(dfs_result) != len(bfs_result):
            print(
                f"\nРізниця: DFS знайшов шлях довжиною {len(dfs_result) - 1}, "
                f"а BFS знайшов шлях довжиною {len(bfs_result) - 1}"
            )
        else:
            print("\nОбидва алгоритми знайшли шлях однакової довжини")

    return dfs_result, bfs_result


def main():
    """Головна функція для демонстрації роботи алгоритмів"""
    graph = GraphFactory.create_social_network()

    print("=" * 60)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS")
    print("=" * 60)

    compare_algorithms(graph, "Анна", "Наталія")


if __name__ == "__main__":
    main()
