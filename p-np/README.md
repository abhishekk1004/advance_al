# P, NP, NP-Complete, NP-Hard

These classes are defined for computational problems, especially decision problems (questions with YES/NO answers).

## P
Decision problems solvable by a deterministic algorithm in polynomial time, e.g. O(n), O(n²), O(n³). Examples include graph reachability and whether a number is even.

## NP
Decision problems whose YES answers have certificates verifiable in polynomial time. NP does **not** mean “not polynomial.” Every P problem is in NP: if we can solve it efficiently, we can verify it efficiently.

Example: Hamiltonian Cycle decision. A certificate is a proposed cycle; checking that it visits each vertex once and returns to start is polynomial.

## NP-hard
A problem is NP-hard if every problem in NP can be polynomial-time reduced to it. It may be an optimization problem, may not be a decision problem, and need not be in NP.

## NP-complete
A decision problem is NP-complete when:
1. It belongs to NP.
2. It is NP-hard.

If any NP-complete problem has a polynomial-time algorithm, then P=NP.

```mermaid
flowchart TD
    NP["NP"] --> P["P (subset of NP)"]
    NP --> NPC["NP-Complete"]
    NPC --> NPH["NP-Hard region includes NP-Complete"]
    NPH --> Outside["Some NP-hard problems may be outside NP"]
```

## Reduction
A polynomial reduction A ≤p B transforms any instance of A into an instance of B in polynomial time, preserving YES/NO answers. To show B is NP-hard, reduce a known NP-hard problem A **to B** (direction matters).

## Caution
P vs NP is unresolved. Do not assert that all NP problems are NP-complete or that NP-hard means impossible to solve.
