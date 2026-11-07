# Real-World Applications

## Route planning
A city map is a weighted graph: intersections are nodes, roads are edges. A* can use straight-line distance as h(n). Real systems also account for traffic and changing edge weights.

## Cloud-resource optimization
Selecting indivisible workloads for a limited instance budget resembles 0/1 knapsack. Values may represent priority or expected benefit; weights may represent memory or cost. Real constraints can include CPU, RAM, dependencies, and service-level agreements.

## Database indexing
BST variants support ordered in-memory operations. B-tree/B+ tree designs reduce disk I/O by packing many keys into each page. B+ linked leaves support range queries efficiently.

## Scheduling
Job scheduling may be combinatorial. Greedy rules (earliest deadline, shortest processing time) are fast, but their quality depends on the objective and constraints. Use exact solvers for small instances as baselines.
