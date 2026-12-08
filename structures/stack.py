"""Stack (LIFO) berbasis Array List; dipakai DFS iteratif."""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):              # O(1) amortized
        self._items.append(item)

    def pop(self):                     # O(1)
        if not self._items:
            raise IndexError("Stack kosong")
        return self._items.pop()

    def peek(self):                    # O(1)
        if not self._items:
            raise IndexError("Stack kosong")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def size(self):
        return len(self._items)

    def __len__(self):
        return len(self._items)
