# Recursion and Tree Structures

## Recursive definition
A recursive definition contains:
1. Base case(s): stop the recursion.
2. Recursive case: define a problem in terms of smaller instances.

Example factorial:
- 0! = 1 (base)
- n! = n × (n−1)! for n>0

Recursion must progress toward a base case; otherwise stack overflow / infinite recursion may occur.

## BST
For each node: keys in left subtree are smaller; keys in right subtree are larger (assuming distinct keys). Search/insert average O(log n) if balanced, worst O(n) if skewed.

## AVL
A self-balancing BST with balance factor height(left) − height(right) in {-1,0,1}. Rotations restore balance. Search/insert/delete O(log n).

## Red-Black tree
A BST with color rules that constrain height:
- root black; red nodes have black children; every path from a node to descendant NIL leaves has equal black height.
Operations O(log n); balancing uses rotations and recoloring.

## B-tree
A multiway balanced search tree optimized for block/page storage. Internal nodes can contain multiple keys and children. All leaves are at the same depth.

## B+ tree
Internal nodes primarily guide search; records or record pointers are stored at leaves, and leaves are linked for range scans. Common in database indexes and file systems.

```mermaid
flowchart TD
  Root["B+ tree internal node"] --> L["Leaf: keys + records"]
  Root --> M["Leaf: keys + records"]
  Root --> R["Leaf: keys + records"]
  L --- M
  M --- R
```
