# Day 1
# Question / Problem Statement
# Write a method in the LinkedList class that reverses a linked list.
# Traverse the list, reverse the direction of each pointer,
# and update the head to the last node.
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
# LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None
# Method to adding nodes
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
# Method to reverse an linked list
    def reverse(self):
        prev = None
        current = self.head
# Traversing the list and reversing pointers
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
# Method to displaying list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("null")
# executing program
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
print("Input List:")
ll.display()
ll.reverse()
print("Reversed List:")
ll.display()
