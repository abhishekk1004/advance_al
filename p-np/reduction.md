# Polynomial-Time Reduction: Conceptual Example

Suppose a known NP-complete problem A can be transformed into problem B:
A ≤p B.

If B had a polynomial-time solver, then we could:
1. Transform A's input into B's input in polynomial time.
2. Solve B in polynomial time.
3. Interpret the answer as A's answer.

Thus A would also be solvable in polynomial time. This is why the reduction supports the claim that B is at least as hard as A.

For a formal proof, define the transformation, prove answer preservation in both directions, and prove the transformation runs in polynomial time.
