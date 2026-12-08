"""Single Linked List (dipakai untuk riwayat pencarian)."""
from models.node import Node


class SingleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self._size

    def append(self, data):            # O(1) karena ada pointer tail
        node = Node(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, data):           # O(1)
        node = Node(data, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def traverse(self):                # O(n): generator dari head ke tail
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def to_list(self):
        return list(self.traverse())

    def find(self, predicate):         # O(n)
        for data in self.traverse():
            if predicate(data):
                return data
        return None

    def delete_first(self):            # O(1)
        if self.head is None:
            raise IndexError("Linked list kosong")
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return data

    def clear(self):
        self.head = self.tail = None
        self._size = 0
