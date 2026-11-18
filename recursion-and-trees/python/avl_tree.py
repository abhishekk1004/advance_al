class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None
        self.height = 1

def height(node):
    return node.height if node else 0

def update(node):
    node.height = 1 + max(height(node.left), height(node.right))

def balance(node):
    return height(node.left) - height(node.right) if node else 0

def rotate_right(y):
    x, t2 = y.left, y.left.right
    x.right, y.left = y, t2
    update(y); update(x)
    return x

def rotate_left(x):
    y, t2 = x.right, x.right.left
    y.left, x.right = x, t2
    update(x); update(y)
    return y

def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node
    update(node)
    b = balance(node)
    # LL
    if b > 1 and key < node.left.key:
        return rotate_right(node)
    # RR
    if b < -1 and key > node.right.key:
        return rotate_left(node)
    # LR
    if b > 1 and key > node.left.key:
        node.left = rotate_left(node.left)
        return rotate_right(node)
    # RL
    if b < -1 and key < node.right.key:
        node.right = rotate_right(node.right)
        return rotate_left(node)
    return node

def inorder(node):
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []

if __name__ == "__main__":
    root = None
    for x in [30, 20, 10, 25, 28, 27]:
        root = insert(root, x)
    print(inorder(root))
