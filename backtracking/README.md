# Backtracking Algorithms

Backtracking constructs a solution incrementally and abandons a partial solution as soon as it cannot lead to a valid or better solution. It is a form of depth-first search with pruning.

## General procedure

1. Choose the next candidate.
2. Add the candidate to the current state.
3. Apply a constraint or feasibility check.
4. If the partial state is valid, continue recursively.
5. If it cannot lead to a solution, undo the choice.
6. Repeat for the remaining candidates.

Undoing a choice is called **backtracking**.

```mermaid
flowchart TD
    Start["Empty state"] --> Choose["Choose candidate"]
    Choose --> Valid{"Partial state valid?"}
    Valid -- Yes --> Goal{"Complete solution?"}
    Goal -- Yes --> Record["Record solution"]
    Goal -- No --> Recurse["Choose next candidate"]
    Recurse --> Choose
    Valid -- No --> Undo["Undo candidate"]
    Undo --> Choose
```

## State-space tree

A **state-space tree** represents possible states and decisions.

- The root is the initial state.
- An edge represents choosing an action or candidate.
- A child represents the state produced by that action.
- A leaf represents a complete or terminal state.

Backtracking traverses this tree in depth-first order. Pruning removes branches that violate constraints or cannot improve the required answer.

Example: generating sequences of length `n` over `k` choices produces at most `k^n` leaves.

```mermaid
flowchart TD
    R["()"] --> A["(a,)"]
    R --> B["(b,)"]
    A --> AA["(a,a)"]
    A --> AB["(a,b)"]
    B --> BA["(b,a)"]
    B --> BB["(b,b)"]
```

## `k^n` vs `n^k`

These expressions describe different parameter choices and are not generally interchangeable.

| Expression | Typical meaning | Example |
|---|---|---|
| `k^n` | `n` positions, each with `k` choices | Generate strings of length `n` over a `k`-symbol alphabet |
| `n^k` | `k` positions, each with `n` choices | Generate a sequence of length `k` from `n` possible values |

For example:

- `k=3`, `n=4` means at most `3^4 = 81` sequences.
- `n=3`, `k=4` means at most `3^4 = 81` sequences.

The values can happen to be equal in this example, but the variables have different roles in different problems. The expression `n^k` grows exponentially in `k` when `n` is fixed. The expression `k^n` grows exponentially in `n` when `k` is fixed.

In runtime analysis, count the exact candidates explored and distinguish a worst case from an average or pruned case.

## State capture

**State capture** means saving the information needed to describe one partial solution and restore it later. In backtracking, state should include:

- Which choices have been made.
- Which resources or constraints are currently used.
- The current output or partial candidate.
- Enough information to undo only the latest choice.

This can be done by passing immutable copies into recursive calls or by mutating shared structures and explicitly restoring them.

```python
def search(path):
    if goal(path):
        return [path.copy()]

    solutions = []
    for candidate in choices(path):
        path.append(candidate)
        if feasible(path):
            solutions.extend(search(path))
        path.pop()  # restore the captured state
    return solutions
```

`path.copy()` captures a solution snapshot. `path.pop()` restores state before trying the next branch.

## Pruning

Backtracking is useful only if the feasibility test rejects enough branches early. Without pruning, a length-`n` search over `k` choices can examine `k^n` nodes.

## Comparison with brute force

Brute force builds or checks all candidates. Backtracking is still worst-case exponential in many problems, but it can avoid constructing complete candidates whose prefixes cannot work.
