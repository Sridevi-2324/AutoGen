
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def insert(self, data, position):
        if position == 0:
            new_node = Node(data)
            new_node.next = self.head
            self.head = new_node
            return
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of bounds")
            current = current.next
        if current is None:
            raise IndexError("Position out of bounds")
        new_node.next = current.next
        current.next = new_node

    def remove(self, data):
        current = self.head
        if current and current.data == data:
            self.head = current.next
            current = None
            return
        previous = None
        while current and current.data != data:
            previous = current
            current = current.next
        if current is None:
            return
        previous.next = current.next
        current = None

# Test the SinglyLinkedList class
linked_list = SinglyLinkedList()
linked_list.append(10)
linked_list.append(20)
linked_list.append(30)
print("List after appending elements:", linked_list.display()) # Test Case 1

linked_list.insert(15, 1)
print("List after insertion at position 1:", linked_list.display()) # Test Case 2

linked_list.remove(20)
print("List after removing element 20:", linked_list.display()) # Test Case 3
