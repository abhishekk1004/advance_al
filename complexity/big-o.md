# Big-O, Big-Omega, Big-Theta

## Intuition
Imagine an app processing increasingly large lists. We care about the trend in work as n grows.

- O(n): at most proportional to n for sufficiently large n.
- Ω(n): at least proportional to n for sufficiently large n.
- Θ(n): both upper and lower bounds are proportional to n.

## Example
```python
def contains(items, target):
    for item in items:
        if item == target:
            return True
    return False
```
Best case: target first → Ω(1). Worst case: absent or last → O(n). For arbitrary position, the worst-case bound is Θ(n).

## Rules of thumb
- Sequential loops: add costs; nested loops: often multiply.
- Drop constant factors: 3n + 20 is O(n).
- Keep dominant term: n² + n log n is O(n²).
- Recursion needs a recurrence (e.g. merge sort T(n)=2T(n/2)+Θ(n)=Θ(n log n)).
