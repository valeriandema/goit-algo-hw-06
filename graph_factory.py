"""
Фабрика для створення графів соціальних мереж
"""

import networkx as nx


class GraphFactory:
    """
    Фабрика для створення графів соціальних мереж
    """

    @staticmethod
    def create_social_network():
        """
        Створює граф соціальної мережі з різними типами зв'язків
        Повертає об'єкт графа NetworkX
        """
        G = nx.Graph()

        # Група друзів (вершини)
        friends_group = ["Анна", "Богдан", "Віктор", "Галина", "Дмитро"]
        # Родинна група
        family_group = ["Олена", "Ігор", "Катерина", "Леонід", "Марія"]
        # Робоча група
        colleagues_group = ["Наталія", "Олександр", "Петро", "Роман", "Софія"]

        all_users = friends_group + family_group + colleagues_group

        # Додаємо користувачів (вершини)
        for user in all_users:
            G.add_node(user)

        # Зв'язки між друзями
        for i in range(len(friends_group) - 1):
            G.add_edge(friends_group[i], friends_group[i + 1], connection_type="Друзі")

        # Родинні зв'язки
        for i in range(len(family_group) - 1):
            G.add_edge(family_group[i], family_group[i + 1], connection_type="Родина")

        # Робочі зв'язки
        for i in range(len(colleagues_group) - 1):
            G.add_edge(
                colleagues_group[i], colleagues_group[i + 1], connection_type="Колеги"
            )

        # Міжгрупові зв'язки (знайомі)
        G.add_edge("Анна", "Олена", connection_type="Знайомі")
        G.add_edge("Віктор", "Ігор", connection_type="Знайомі")
        G.add_edge("Дмитро", "Катерина", connection_type="Знайомі")
        G.add_edge("Галина", "Наталія", connection_type="Знайомі")
        G.add_edge("Марія", "Олександр", connection_type="Знайомі")
        G.add_edge("Леонід", "Петро", connection_type="Знайомі")
        G.add_edge("Софія", "Богдан", connection_type="Знайомі")
        G.add_edge("Роман", "Віктор", connection_type="Знайомі")

        return G
