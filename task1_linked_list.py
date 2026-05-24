"""
Task 1: Singly Linked List - reverse, merge sort, merge two sorted lists.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        return " -> ".join(str(x) for x in self.to_list())


def reverse_linked_list(lst: LinkedList) -> LinkedList:
    """Reverse a singly linked list by changing node links."""
    prev = None
    current = lst.head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    lst.head = prev
    return lst


def merge_sort_linked_list(head: Node) -> Node:
    """Sort a singly linked list using merge sort."""
    if not head or not head.next:
        return head

    # Split the list into two halves
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    mid = slow.next
    slow.next = None

    left = merge_sort_linked_list(head)
    right = merge_sort_linked_list(mid)

    return _merge(left, right)


def _merge(left: Node, right: Node) -> Node:
    """Merge two sorted linked lists into one sorted list."""
    dummy = Node(0)
    current = dummy
    while left and right:
        if left.data <= right.data:
            current.next = left
            left = left.next
        else:
            current.next = right
            right = right.next
        current = current.next
    current.next = left if left else right
    return dummy.next


def sort_linked_list(lst: LinkedList) -> LinkedList:
    """Return a new sorted LinkedList."""
    lst.head = merge_sort_linked_list(lst.head)
    return lst


def merge_two_sorted_lists(lst1: LinkedList, lst2: LinkedList) -> LinkedList:
    """Merge two sorted linked lists into one sorted linked list."""
    merged = LinkedList()
    merged.head = _merge(lst1.head, lst2.head)
    return merged


if __name__ == "__main__":
    # Demonstrate reverse
    ll = LinkedList()
    for val in [3, 1, 4, 1, 5, 9, 2, 6]:
        ll.append(val)
    print("Original:  ", ll)
    reverse_linked_list(ll)
    print("Reversed:  ", ll)

    # Demonstrate sort
    ll2 = LinkedList()
    for val in [7, 2, 9, 1, 5, 3]:
        ll2.append(val)
    print("\nUnsorted:  ", ll2)
    sort_linked_list(ll2)
    print("Sorted:    ", ll2)

    # Demonstrate merge two sorted lists
    a = LinkedList()
    for val in [1, 3, 5, 7]:
        a.append(val)
    b = LinkedList()
    for val in [2, 4, 6, 8]:
        b.append(val)
    print("\nList A:    ", a)
    print("List B:    ", b)
    merged = merge_two_sorted_lists(a, b)
    print("Merged:    ", merged)
