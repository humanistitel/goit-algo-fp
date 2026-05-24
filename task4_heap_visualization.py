"""
Task 4: Visualize a binary heap as a tree.
Builds a tree structure from a heap array and draws it using networkx + matplotlib.
"""
from __future__ import annotations

import uuid
import heapq

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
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


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=12,
    )
    plt.show()


def heap_array_to_tree(heap: list, index: int = 0) -> Node | None:
    """
    Recursively build a binary tree from a heap array (0-indexed).
    Left child  of index i is at 2*i + 1
    Right child of index i is at 2*i + 2
    """
    if index >= len(heap):
        return None
    node = Node(heap[index])
    node.left = heap_array_to_tree(heap, 2 * index + 1)
    node.right = heap_array_to_tree(heap, 2 * index + 2)
    return node


def visualize_heap(data: list):
    """Build a min-heap from data and visualize it as a binary tree."""
    heap = data[:]
    heapq.heapify(heap)
    print("Heap array:", heap)

    root = heap_array_to_tree(heap)
    draw_tree(root, title="Binary Heap Visualization")


if __name__ == "__main__":
    data = [15, 10, 8, 5, 4, 20, 17, 1, 3, 9]
    visualize_heap(data)
