# Knapsack Problem

Given items with value vᵢ and weight wᵢ, choose items under capacity W to maximize total value.

## Fractional knapsack
Items may be divided. Sort by value/weight ratio and take greedily. This is optimal; sorting costs O(n log n).

## 0/1 knapsack
Each item is either selected (1) or not (0). Greedy by ratio is not always optimal. Dynamic programming runs O(nW) time and O(W) memory (pseudo-polynomial: depends on numeric capacity W).

## Brute force
Try all 2ⁿ subsets. Exact, but exponential. For n around 8–20 it can be useful as a teaching baseline depending on runtime.

### Real-world analogies
- 0/1: selecting indivisible packages for a delivery vehicle.
- Fractional: filling a tank with divisible fuel/material.
