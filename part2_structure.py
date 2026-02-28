class Stack:
    def __init__(self):
        self._data = []

    def push(self, x):
        self._data.append(x)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)


# -------- TEST CODE (OUTSIDE CLASS) --------

s = Stack()
s.push(10)
s.push(20)

print("peek =", s.peek())
print("pop  =", s.pop())
print("pop  =", s.pop())
class Queue:
    def __init__(self):
        self._data = []
        self._front = 0

    def enqueue(self, x):
        self._data.append(x)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        x = self._data[self._front]
        self._front += 1

        # cleanup so list doesn't grow forever
        if self._front > 50 and self._front > len(self._data) // 2:
            self._data = self._data[self._front:]
            self._front = 0

        return x

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._data[self._front]

    def is_empty(self):
        return self.size() == 0

    def size(self):
        return len(self._data) - self._front
    print("\n--- Queue Test ---")

q = Queue()
q.enqueue("A")
q.enqueue("B")
q.enqueue("C")

print("dequeue =", q.dequeue())  # A
print("peek    =", q.peek())     # B
print("dequeue =", q.dequeue())  # B
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, x):
        self.head = Node(x, self.head)

    def insert_end(self, x):
        new_node = Node(x)
        if self.head is None:
            self.head = new_node
            return

        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def delete_value(self, x):
        cur = self.head
        prev = None

        while cur is not None:
            if cur.value == x:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                return True
            prev = cur
            cur = cur.next

        return False

    def find(self, x):
        cur = self.head
        while cur is not None:
            if cur.value == x:
                return True
            cur = cur.next
        return False

    def to_list(self):
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out
    print("\n--- Linked List Test ---")

ll = SinglyLinkedList()

ll.insert_front(2)
ll.insert_front(1)
ll.insert_end(3)

print("list =", ll.to_list())          # [1, 2, 3]
print("find 2 =", ll.find(2))          # True
print("delete 2 =", ll.delete_value(2))
print("list =", ll.to_list())          # [1, 3]