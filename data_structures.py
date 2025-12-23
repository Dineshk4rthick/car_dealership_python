"""
Custom Data Structures Module
Demonstrates implementation of Queue, Stack, and Binary Search Tree
"""

# ============ QUEUE IMPLEMENTATION ============
# Used for customer booking queue (FIFO - First In First Out)

class Queue:
    def __init__(self):
        """Initialize empty queue using list"""
        self.items = []
    
    def is_empty(self):
        """Check if queue is empty"""
        return len(self.items) == 0
    
    def enqueue(self, item):
        """Add item to the rear of queue"""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return item from front of queue"""
        if self.is_empty():
            return None
        return self.items.pop(0)
    
    def peek(self):
        """Return front item without removing"""
        if self.is_empty():
            return None
        return self.items[0]
    
    def size(self):
        """Return size of queue"""
        return len(self.items)
    
    def display(self):
        """Display all items in queue"""
        return self.items


# ============ STACK IMPLEMENTATION ============
# Used for undo operations or viewing history (LIFO - Last In First Out)

class Stack:
    def __init__(self):
        """Initialize empty stack using list"""
        self.items = []
    
    def is_empty(self):
        """Check if stack is empty"""
        return len(self.items) == 0
    
    def push(self, item):
        """Add item to top of stack"""
        self.items.append(item)
    
    def pop(self):
        """Remove and return item from top of stack"""
        if self.is_empty():
            return None
        return self.items.pop()
    
    def peek(self):
        """Return top item without removing"""
        if self.is_empty():
            return None
        return self.items[-1]
    
    def size(self):
        """Return size of stack"""
        return len(self.items)
    
    def display(self):
        """Display all items in stack"""
        return self.items


# ============ BINARY SEARCH TREE NODE ============

class TreeNode:
    def __init__(self, key, value):
        """Initialize tree node with key and value"""
        self.key = key
        self.value = value
        self.left = None
        self.right = None


# ============ BINARY SEARCH TREE IMPLEMENTATION ============
# Used for efficient searching of cars by price

class BinarySearchTree:
    def __init__(self):
        """Initialize empty BST"""
        self.root = None
    
    def insert(self, key, value):
        """Insert a new node into BST"""
        if self.root is None:
            self.root = TreeNode(key, value)
        else:
            self._insert_recursive(self.root, key, value)
    
    def _insert_recursive(self, node, key, value):
        """Helper method for recursive insertion"""
        if key < node.key:
            if node.left is None:
                node.left = TreeNode(key, value)
            else:
                self._insert_recursive(node.left, key, value)
        else:
            if node.right is None:
                node.right = TreeNode(key, value)
            else:
                self._insert_recursive(node.right, key, value)
    
    def search(self, key):
        """Search for a node by key"""
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        """Helper method for recursive search"""
        if node is None or node.key == key:
            return node
        
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)
    
    def search_range(self, min_key, max_key):
        """Search for all nodes in a price range"""
        result = []
        self._search_range_recursive(self.root, min_key, max_key, result)
        return result
    
    def _search_range_recursive(self, node, min_key, max_key, result):
        """Helper method for range search"""
        if node is None:
            return
        
        if min_key < node.key:
            self._search_range_recursive(node.left, min_key, max_key, result)
        
        if min_key <= node.key <= max_key:
            result.append((node.key, node.value))
        
        if max_key > node.key:
            self._search_range_recursive(node.right, min_key, max_key, result)
    
    def inorder_traversal(self):
        """Return inorder traversal (sorted order)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """Helper method for inorder traversal"""
        if node:
            self._inorder_recursive(node.left, result)
            result.append((node.key, node.value))
            self._inorder_recursive(node.right, result)


# ============ UTILITY: SORTING ALGORITHMS ============
# Bubble Sort for sorting cars by different attributes

def bubble_sort(arr, key_func):
    """
    Bubble sort implementation
    arr: list of items to sort
    key_func: function to extract comparison key
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if key_func(arr[j]) > key_func(arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


# ============ UTILITY: LINEAR SEARCH ============

def linear_search(arr, target, key_func):
    """
    Linear search implementation
    arr: list to search in
    target: value to search for
    key_func: function to extract comparison key
    """
    for i, item in enumerate(arr):
        if key_func(item) == target:
            return i
    return -1
