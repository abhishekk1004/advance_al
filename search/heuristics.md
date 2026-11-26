# Heuristic Functions

A heuristic h(n) estimates the remaining cost from state n to a goal.

## Admissible
h(n) ≤ h*(n), where h*(n) is the true minimum remaining cost. It never overestimates.
Example for a road map: straight-line distance to destination is admissible if roads cannot be shorter than straight-line distance.

## Non-admissible
There exists a state where h(n) > h*(n). It can guide search aggressively, but optimality may be lost.

## Consistency (monotonicity)
h(n) ≤ cost(n,n') + h(n') for every edge, and h(goal)=0. Consistency implies admissibility under standard assumptions.

A heuristic is a useful estimate, not a guaranteed exact distance.
