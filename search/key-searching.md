# Searching for Keys

A key is a value used to identify, locate, or retrieve a record. Searching means finding a matching key or determining that no matching key exists.

Examples include finding a student record by roll number, a dictionary entry by word, or an employee record by ID. The result may contain an index, an object, a pointer, or a success/failure state.

## Search concepts

- **Key:** the identifier compared with stored records.
- **Search key:** the key supplied by the caller.
- **Successful search:** a matching key is found.
- **Unsuccessful search:** the key is absent.
- **Search space:** the collection in which the key is sought.
- **Preprocessing:** sorting or indexing data before repeated searches.
- **Search cost:** comparisons, table probes, memory accesses, or expected time.

Before choosing a search method, consider:

1. Is the data sorted or can it be sorted?
2. How large is the collection?
3. Are searches more frequent than inserts and deletes?
4. Is worst-case or average-case behavior more important?
5. Is the key value suitable for direct hashing?

## Types of key searching

| Method | Data requirement | Average time | Worst time | Main advantage |
|---|---|---:|---:|---|
| Linear search | None | `O(n)` | `O(n)` | Works on unsorted or linked data |
| Binary search | Sorted random-access collection | `O(log n)` | `O(log n)` | Fast repeated searches |
| Hash table | Hash function and storage table | `O(1)` | `O(n)` | Direct key lookup |

## Linear search

Linear search examines elements in sequence until it finds the key or reaches the end.

```python
def linear_search(items, key):
    for index, value in enumerate(items):
        if value == key:
            return index
    return -1
```

### Linear search algorithm

1. Start at the first element.
2. Compare the current element with the key.
3. If it matches, return the position.
4. Otherwise, move to the next element.
5. If the collection ends, report failure.

Linear search works on unsorted arrays and linked lists. Its worst case occurs when the key is absent or is the last element. With `n` elements:

- Best case: `O(1)` comparison
- Average case: `O(n)` comparisons
- Worst case: `O(n)` comparisons
- Extra space: `O(1)`

Sentinel search can reduce loop comparisons in low-level implementations, but it does not change asymptotic complexity.

# Binary Search

Binary search repeatedly divides a sorted search interval in half.

## What binary search requires

- The collection must be sorted by the key.
- The collection must support index access in `O(1)`, such as a Python list or array.
- Ordering must match the search key: for example, increasing numeric or lexicographic order.

## How binary search works

Given sorted values:

```text
[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
```

To search for `23`:

1. Examine the middle element `16`.
2. Because `23 > 16`, discard the left half.
3. Examine the middle of `[23, 38, 56, 72, 91]`, which is `56`.
4. Because `23 < 56`, discard the right half.
5. Examine `23` and return success.

```mermaid
flowchart LR
    A["Sorted interval"] --> B["Compare key with middle"]
    B --> C["Key smaller"]
    B --> D["Key equal"]
    B --> E["Key larger"]
    C --> F["Search left half"]
    E --> G["Search right half"]
    D --> H["Return index"]
```

## Iterative implementation

```python
def binary_search_iterative(items, key):
    low = 0
    high = len(items) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == key:
            return mid
        if items[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1
```

The formula `low + (high - low) // 2` avoids overflow in languages that have fixed-width integer indices.

## Recursive implementation

```python
def binary_search_recursive(items, key, low=None, high=None):
    if low is None:
        low = 0
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1

    mid = low + (high - low) // 2
    if items[mid] == key:
        return mid
    if items[mid] < key:
        return binary_search_recursive(items, key, mid + 1, high)
    return binary_search_recursive(items, key, low, mid - 1)
```

The iterative version uses `O(1)` extra space. A recursive implementation uses `O(log n)` call-stack space.

## Binary search time complexity

Let `n` be the number of elements.

- Each iteration removes approximately half of the interval.
- The worst-case interval size sequence is approximately `n, n/2, n/4, ..., 1`.
- The number of iterations is at most `ceil(log2(n + 1))`.

| Case | Complexity |
|---|---:|
| Best | `O(1)` |
| Average | `O(log n)` |
| Worst | `O(log n)` |
| Extra iterative space | `O(1)` |
| Extra recursive space | `O(log n)` |

Binary search does not outperform linear search for one small or unsorted search. Building and maintaining sorting can dominate if insertions are frequent.

## Real-life binary search examples

- Finding a word in a printed or electronic dictionary.
- Searching a sorted student roll-number list.
- Looking up a date or time in a sorted log.
- Locating a version number in sorted release data.
- Phone number lookup in a maintained sorted index.
- Finding the first element at or above a threshold.

For a real-life threshold search, binary search can locate an insertion point without finding an exact match.

# Hashing

Hashing converts a key into an integer index in a hash table. It provides efficient average-case lookup, insertion, and deletion.

## What is a hash table?

A hash table is an array of buckets. The table uses a hash function to place a key into a bucket and to find it again.

```text
key -> hash function -> bucket index -> bucket
```

For a table with `m` buckets:

```text
index = hash(key) mod m
```

An example dictionary:

```text
"cat"  -> 42 mod 10 -> bucket 2
"dog"  -> 17 mod 10 -> bucket 7
"ant"  -> 42 mod 10 -> bucket 2
```

If `"cat"` and `"ant"` receive the same bucket, a collision has occurred.

## Components of hashing

1. **Key:** the identifier being stored or retrieved.
2. **Hash function:** converts a key to an integer.
3. **Hash value:** the integer returned before reducing it to a table size.
4. **Table size:** usually a positive integer `m`.
5. **Bucket:** a table position at index `0` to `m - 1`.
6. **Collision resolution:** a method for handling keys mapped to the same bucket.
7. **Load factor:** `alpha = number_of_entries / table_size`.

Higher load factors increase collision probability and normally reduce performance.

# Hash function

A hash function should:

- Use the key deterministically.
- Spread keys uniformly across buckets.
- Be fast to calculate.
- Minimize avoidable collisions.
- Produce valid indexes from `0` to `m - 1`.

Poorly chosen hash functions can create clustering. Identical or related keys should not all map to the same small region.

## Types of hash functions

### Division method

```text
h(k) = k mod m
```

Example with `m = 10`:

```text
h(42) = 42 mod 10 = 2
h(57) = 57 mod 10 = 7
```

The table size should be chosen carefully. Powers of two can expose low-order-bit patterns in keys. Prime numbers often perform better for many integer distributions, although no table size can compensate for poor key distribution.

### Mid-square method

1. Square the integer key.
2. Extract several middle digits or bits.
3. Reduce the extracted value modulo `m`.

For example:

```text
k = 57
k^2 = 3249
middle digits = 24
h(57) = 24 mod 10 = 4
```

In practice, a fixed implementation extracts a fixed-width set of middle bits. This avoids manually choosing arbitrary decimal digits.

### Multiplication method

```text
h(k) = floor(m * ((k * A) mod 1))
```

Here `A` is a constant between `0` and `1`. This is often used with numeric keys and powers-of-two table sizes.

### Folding method

The key is divided into groups of digits. The groups are added or combined, and the result is reduced modulo `m`.

Example:

```text
k = 12345678
groups = 1234, 5678
sum = 6912
h(k) = 6912 mod 10 = 2
```

Folding can handle keys larger than a machine-sized integer.

### Hashing strings

For a string, a polynomial-style hash is commonly used:

```python
def string_hash(key, table_size):
    value = 0
    for character in key:
        value = (value * 31 + ord(character)) % table_size
    return value
```

The same function must be used when inserting and retrieving the key.

# Collision resolution

A collision occurs when two different keys produce the same table index.

## Open hashing (separate chaining)

Terminology varies. In this guide, **open hashing** means separate chaining: each bucket stores a list or linked structure containing all colliding entries.

```text
bucket 0 -> [(key, value)]
bucket 1 -> empty
bucket 2 -> [(cat, 1)] -> [(ant, 4)]
```

Operations search the key within the selected bucket.

Advantages:

- Deletion is usually easy.
- The table can handle a load factor above `1`.
- It does not require a fixed probe sequence.

Disadvantages:

- Linked buckets add memory overhead.
- Cache locality can be poor.
- A bad hash function degrades operations toward linear-list behavior.

### Separate chaining complexity

Let `m` be the bucket count and `n` the entry count. Average load factor is `alpha = n/m`.

| Operation | Average |
|---|---:|
| Search | `O(1 + alpha)` |
| Insert | `O(1 + alpha)` |
| Delete | `O(1 + alpha)` |

With uniform hashing and a load factor kept constant, average operations are `O(1)`. Worst-case operations are `O(n)` if every key enters one bucket.

## Closed hashing (open addressing)

In some texts, this is called closed hashing. It means all entries remain in the hash table array; when a collision occurs, the algorithm probes for another empty or matching slot.

The general probe sequence is:

```text
h(k, i) = (h(k) + f(i)) mod m
```

where `i = 0, 1, 2, ...`.

### Linear probing

```text
f(i) = i
h(k, i) = (h(k) + i) mod m
```

After a collision, test the next slot, then the next, and continue cyclically.

Example:

```text
h(42) = 2
slots: [20 at 0, _, 42 at 2, _, ...]
insert 52: 52 -> collision at 2 -> test 3 -> insert at 3
```

Advantages:

- Simple implementation.
- Good cache locality.

Disadvantages:

- Primary clustering can form long runs.
- Performance deteriorates as the table becomes full.

Linear probing requires deleted entries to be marked as tombstones or the table to be rebuilt. Re-inserting or searching must distinguish an empty slot from a deleted slot.

### Quadratic probing

```text
f(i) = c1*i + c2*i^2
h(k, i) = (h(k) + c1*i + c2*i^2) mod m
```

A common variant uses `i^2`:

```text
h(k, i) = (h(k) + i^2) mod m
```

It tests offsets `0, 1, 4, 9, 16, ...` modulo `m`.

Advantages:

- Reduces primary clustering compared with linear probing.

Disadvantages:

- It can suffer secondary clustering because keys with the same initial position follow the same sequence.
- With certain table sizes and constants, it may not examine every table slot.

Quadratic probing is most reliable with a prime table size and suitable probing constants. The table must retain enough empty slots.

## Comparison of collision strategies

| Strategy | Storage | Deleted entries | Clustering | Typical use |
|---|---|---|---|---|
| Separate chaining | Buckets and lists | Remove list node | No probe clustering | General-purpose dictionaries |
| Linear probing | Table slots | Tombstone or rebuild | Primary clustering | Dense tables with good caches |
| Quadratic probing | Table slots | Tombstone or rebuild | Secondary clustering | Alternative open addressing |

Terminology note: some books call chaining **closed addressing** and open addressing **open hashing**. The underlying implementation is more important than the name. State the convention used by your course or library.

# Hash table complexity

Assuming a good hash function and a maintained load factor:

| Operation | Average |
|---|---:|
| Insert | `O(1)` |
| Search | `O(1)` |
| Delete | `O(1)` |

Worst-case insert/search/delete can be `O(n)`, usually because of collisions or hash-code defects.

Hash tables are preferred for lookup-oriented keys. Binary search is preferred when sorted order, range queries, lower/upper bounds, or deterministic worst-case lookup is required.
