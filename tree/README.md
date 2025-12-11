# Binary Search and AVL Trees

This folder contains focused Python implementations of two self-contained tree structures.

## Files

- `bst.py` - binary search tree with insert, search, delete, and traversals
- `avl.py` - self-balancing AVL tree with insertion, deletion, balancing, and traversal demonstrations

## Running the examples

```bash
python tree/bst.py
python tree/avl.py
```

## BST operations

For a node with key `k`:

- Keys in the left subtree are less than `k`.
- Keys in the right subtree are greater than `k`.
- Duplicate keys are ignored.

Average search, insert, and delete time is `O(log n)` for a reasonably balanced tree. In the worst case, a skewed tree is `O(n)`.

## AVL operations

An AVL tree maintains a balance factor in `{-1, 0, 1}` for every node:

```text
balance factor = height(left) - height(right)
```

Insertion or deletion that leaves a node with balance factor `2` or `-2` triggers rotations. Search, insert, and delete require `O(log n)` time, and the tree stores `O(n)` nodes.
