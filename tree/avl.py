class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    @staticmethod
    def height(node):
        return node.height if node else 0

    def balance_factor(self, node):
        """Height of left subtree minus height of right subtree."""
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    def balance_factor_of(self, key):
        """Balance factor of the node holding key, or None if key is absent."""
        node = self.find(key)
        return self.balance_factor(node) if node else None

    def find(self, key):
        node = self.root
        while node and node.key != key:
            node = node.left if key < node.key else node.right
        return node

    def _update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def _rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        self._update_height(node)
        bf = self.balance_factor(node)

        if bf > 1:  # left heavy
            if self.balance_factor(node.left) < 0:  # Left-Right case
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)  # Left-Left case

        if bf < -1:  # right heavy
            if self.balance_factor(node.right) > 0:  # Right-Left case
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)  # Right-Right case

        return node

    def insert(self, key):
        """Insert key (duplicates are ignored)."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node
        return self._rebalance(node)

    def delete(self, key):
        """Delete key if present."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return self._rebalance(node)

    def inorder(self):
        result = []

        def walk(node):
            if node:
                walk(node.left)
                result.append(node.key)
                walk(node.right)

        walk(self.root)
        return result

    def preorder(self):
        result = []

        def walk(node):
            if node:
                result.append(node.key)
                walk(node.left)
                walk(node.right)

        walk(self.root)
        return result

    def show(self):
        """Print the tree sideways with each node's balance factor."""
        def walk(node, depth):
            if node:
                walk(node.right, depth + 1)
                print("    " * depth + f"{node.key} (bf={self.balance_factor(node)})")
                walk(node.left, depth + 1)

        walk(self.root, 0)


if __name__ == "__main__":
    tree = AVLTree()
    keys = [10, 20, 30, 40, 50, 25]
    for k in keys:
        tree.insert(k)

    print(f"After inserting {keys}:")
    print("  In-order :", tree.inorder())
    print("  Pre-order:", tree.preorder())
    tree.show()

    print("\nBalance factors:")
    for k in [30, 20, 40, 10]:
        print(f"  Node {k}: {tree.balance_factor_of(k)}")
    print("  Node 99:", tree.balance_factor_of(99))

    for k in [40, 50]:
        tree.delete(k)
    print("\nAfter deleting 40 and 50:")
    print("  In-order :", tree.inorder())
    print("  Pre-order:", tree.preorder())
    tree.show()
