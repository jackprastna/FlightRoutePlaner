"""Queue (FIFO) berbasis linked node; dipakai BFS.
Memakai head/tail agar enqueue dan dequeue sama-sama O(1)
(list.pop(0) akan O(n))."""
from models.node import Node


class Queue:
    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def enqueue(self, item):           # O(1)
        node = Node(item)
        if self._rear is None:
            self._front = self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self):                 # O(1)
        if self._front is None:
            raise IndexError("Queue kosong")
        data = self._front.data
        self._front = self._front.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return data

    def front(self):
        if self._front is None:
            raise IndexError("Queue kosong")
        return self._front.data

    def rear(self):
        if self._rear is None:
            raise IndexError("Queue kosong")
        return self._rear.data

    def is_empty(self):
        return self._front is None

    def size(self):
        return self._size

    def __len__(self):
        return self._size
