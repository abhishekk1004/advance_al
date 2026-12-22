class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Insert key into the BST (duplicates are ignored)."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False
        
    def delete(self, key):
        """Delete key from the BST if present."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None  # key not found
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Case 1 & 2: zero or one child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Case 3: two children -> replace with in-order successor
            successor = self._min_node(node.right)
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return node

    @staticmethod
    def _min_node(node):
        while node.left is not None:
            node = node.left
        return node

    # ---------- Traversals ----------
    def inorder(self):
        """Left -> Root -> Right (gives sorted order)."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    def preorder(self):
        """Root -> Left -> Right."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.key)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        """Left -> Right -> Root."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.key)


def print_traversals(tree):
    print("  In-order  :", tree.inorder())
    print("  Pre-order :", tree.preorder())
    print("  Post-order:", tree.postorder())


if __name__ == "__main__":
    tree = BST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(k)

    print("After inserting 50, 30, 70, 20, 40, 60, 80:")
    print_traversals(tree)

    print("\nSearch 40:", tree.search(40))
    print("Search 99:", tree.search(99))

    tree.delete(20)  # leaf node
    print("\nAfter deleting 20 (leaf):")
    print_traversals(tree)

    tree.delete(30)  # node with one child
    print("\nAfter deleting 30 (one child):")
    print_traversals(tree)

    tree.delete(50)  # root with two children
    print("\nAfter deleting 50 (root, two children):")
    print_traversals(tree)
