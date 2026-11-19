class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        cur = self.root
        while True:
            if key == cur.key:
                return  # ignore duplicate
            if key < cur.key:
                if cur.left is None:
                    cur.left = Node(key); return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(key); return
                cur = cur.right

    def search(self, key):
        cur = self.root
        while cur:
            if key == cur.key: return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def inorder(self):
        result = []
        def visit(node):
            if node:
                visit(node.left); result.append(node.key); visit(node.right)
        visit(self.root)
        return result

if __name__ == "__main__":
    tree = BST()
    for key in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        tree.insert(key)
    print(tree.inorder())
    print(tree.search(7))
