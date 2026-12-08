"""Node generik untuk Single Linked List dan Queue."""


class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node
