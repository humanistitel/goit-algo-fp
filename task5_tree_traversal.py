"""
Task 5: Visualize DFS and BFS traversals of a binary tree.
Node colors change from dark to light shades according to the visit order.
Uses an explicit stack (DFS) and a queue (BFS) — no recursion.
"""
from __future__ import annotations

from collections import deque
import uuid

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def _color_gradient(n: int) -> list[str]:
    """
    Generate `n` hex colors progressing from dark blue to light blue.
    First visited node gets the darkest color, last gets the lightest.
    """
    colors = []
    for i in range(n):
        # Interpolate from dark (#0D1B6E) to light (#D4E6FF)
        ratio = i / max(n - 1, 1)
        r = int(13 + ratio * (212 - 13))
        g = int(27 + ratio * (230 - 27))
        b = int(110 + ratio * (255 - 110))
        colors.append(f"#{r:02X}{g:02X}{b:02X}")
    return colors


def dfs_iterative(root: Node) -> list[Node]:
    """Depth-first traversal using an explicit stack."""
    if not root:
        return []
    visited_order = []
    stack = [root]
    visited_ids = set()
    while stack:
        node = stack.pop()
        if node.id in visited_ids:
            continue
        visited_ids.add(node.id)
        visited_order.append(node)
        # Push right first so left is processed first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return visited_order


def bfs_iterative(root: Node) -> list[Node]:
    """Breadth-first traversal using an explicit queue."""
    if not root:
        return []
    visited_order = []
    queue = deque([root])
    visited_ids = set()
    while queue:
        node = queue.popleft()
        if node.id in visited_ids:
            continue
        visited_ids.add(node.id)
        visited_order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return visited_order


def draw_traversal(root: Node, traversal_order: list[Node], title: str):
    """Draw the tree with nodes colored according to traversal order."""
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    # Map node id -> color
    n = len(traversal_order)
    gradient = _color_gradient(n)
    color_map = {node.id: gradient[i] for i, node in enumerate(traversal_order)}

    node_colors = [color_map.get(node_id, "#AAAAAA") for node_id in tree.nodes()]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=node_colors,
        font_size=12,
        font_color="white",
    )
    plt.show()


if __name__ == "__main__":
    # Build the example tree from the task
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    dfs_order = dfs_iterative(root)
    print("DFS order:", [n.val for n in dfs_order])
    draw_traversal(root, dfs_order, "DFS Traversal (dark = visited first)")

    bfs_order = bfs_iterative(root)
    print("BFS order:", [n.val for n in bfs_order])
    draw_traversal(root, bfs_order, "BFS Traversal (dark = visited first)")
