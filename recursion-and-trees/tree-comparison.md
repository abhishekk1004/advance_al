# Tree Comparison

| Structure | Balancing rule | Search | Typical use |
|---|---|---:|---|
| BST | None | average O(log n), worst O(n) | simple in-memory ordered data |
| AVL | strict height balance | O(log n) | lookup-heavy workloads |
| Red-Black | color invariants | O(log n) | general-purpose ordered maps/sets |
| B-tree | multiway, same leaf depth | O(log n) | disk/page indexes |
| B+ tree | data at leaves, linked leaves | O(log n), efficient range scan | database indexes |

Complexity assumes standard implementations and bounded key comparisons. B-tree “logarithmic” height is measured in number of levels; each node can hold many keys.
