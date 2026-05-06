from datetime import datetime

class ClassNode:
    def __init__(self, key: float, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key: float, value):
        def recursion(node: ClassNode):
            if key < node.key:
                if node.left == None:
                    node.left = ClassNode(key, value)
                else:
                    recursion(node.left)
            elif key == node.key:
                node.value = value
            else:
                if node.right == None:
                    node.right = ClassNode(key, value)
                else:
                    recursion(node.right)

        if self.root == None:
            self.root = ClassNode(key, value)
        elif self.root.key == key:
            self.root.value = value
        else:
            recursion(self.root)

    def search(self, key):
        def recursion(node: ClassNode):
            if node is None:
                raise KeyError("Заданого ключа немає в дереві.")
            
            if key == node.key:
                return node
            elif key < node.key:
                return recursion(node.left)
            else:
                return recursion(node.right)
        return recursion(self.root)
    
    def find_min(self, node: ClassNode):
        if node is None:
            return None
        else:
            if node.left is None:
                return node
            else:
                return self.find_min(node.left)
            
    def find_max(self, node: ClassNode):
        if node is None:
            return None
        else:
            if node.right is None:
                return (node.key, node.value)
            else:
                return self.find_max(node.right)
            
    def inorder_traversal(self, node: ClassNode):
        if node is None:
            return
        else:
            yield from self.inorder_traversal(node.left)
            yield node
            yield from self.inorder_traversal(node.right)

    def get_height(self) -> int:
        depth = 0
        def recursion(c_depth, c_node: ClassNode):
            nonlocal depth
            if c_node is None:
                if c_depth > depth:
                    depth = c_depth
            else:
                c_depth += 1
                recursion(c_depth, c_node.left)
                recursion(c_depth, c_node.right)
        recursion(depth, self.root)
        return depth
    
    def find_range(self, min_key, max_key):
        return [x for x in self.inorder_traversal(self.root) if x[0] >= min_key and x[0] <= max_key]
    
    def delete(self, node: ClassNode, key):
        if node == None:
            return None
        
        if key < node.key:
            node.left = self.delete(node.left, key)
        elif key > node.key:
            node.right = self.delete(node.right, key)
        else:
            if node.left == None:
                return node.right
            elif node.right == None:
                return node.left
            min_node = self.find_min(node.right)
            node.key = min_node.key
            node.right = self.delete(node.right, min_node.key)
        
        return node