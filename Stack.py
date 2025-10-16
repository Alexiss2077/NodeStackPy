from Node import Node

class MyStack:
    def __init__(self):
        self.top = None
        self.count = 0

    def push(self, value):
        new_node = Node(value, self.top)
        self.top = new_node
        self.count += 1

    def pop(self):
        if self.is_empty():
            raise Exception("La pila está vacía.")
        val = self.top.value
        self.top = self.top.next
        self.count -= 1
        return val

    def peek(self):
        if self.is_empty():
            raise Exception("La pila está vacía.")
        return self.top.value

    def contains(self, value):
        current = self.top
        while current:
            if current.value == value:
                return True
            current = current.next
        return False

    def is_empty(self):
        return self.top is None

    def clear(self):
        self.top = None
        self.count = 0

    def __len__(self):
        return self.count

    def __str__(self):
        result = []
        current = self.top
        while current:
            result.append(str(current.value))
            current = current.next
        return "\n".join(result) if result else "(pila vacía)"
