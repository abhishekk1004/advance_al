"""Linear search, binary search, and hash-table key-search examples."""


def linear_search(items, key):
    for index, value in enumerate(items):
        if value == key:
            return index
    return -1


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


class ChainedHashTable:
    """Separate-chaining hash table."""

    def __init__(self, table_size=11):
        self.table = [[] for _ in range(table_size)]

    def hash_key(self, key):
        if isinstance(key, int):
            return key % len(self.table)
        value = 0
        for character in str(key):
            value = (value * 31 + ord(character)) % len(self.table)
        return value

    def insert(self, key, value):
        bucket = self.table[self.hash_key(key)]
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))

    def search(self, key):
        bucket = self.table[self.hash_key(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return None

    def delete(self, key):
        bucket = self.table[self.hash_key(key)]
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket.pop(index)
                return True
        return False


class OpenAddressingHashTable:
    """Open-addressing hash table with linear or quadratic probing."""

    EMPTY = object()
    DELETED = object()

    def __init__(self, table_size=11, probe="linear"):
        if probe not in {"linear", "quadratic"}:
            raise ValueError("probe must be 'linear' or 'quadratic'")
        self.table = [self.EMPTY] * table_size
        self.probe = probe

    def hash_key(self, key):
        if isinstance(key, int):
            return key % len(self.table)
        value = 0
        for character in str(key):
            value = (value * 31 + ord(character)) % len(self.table)
        return value

    def _probe_indexes(self, key):
        start = self.hash_key(key)
        if self.probe == "linear":
            offsets = (index for index in range(len(self.table)))
        else:
            offsets = (index * index for index in range(len(self.table)))
        for offset in offsets:
            yield (start + offset) % len(self.table)

    def insert(self, key, value):
        first_deleted = None
        for index in self._probe_indexes(key):
            slot = self.table[index]
            if slot is self.DELETED:
                if first_deleted is None:
                    first_deleted = index
            elif slot is self.EMPTY:
                target = first_deleted if first_deleted is not None else index
                self.table[target] = (key, value)
                return
            elif slot[0] == key:
                self.table[index] = (key, value)
                return
        raise OverflowError("Hash table is full")

    def search(self, key):
        for index in self._probe_indexes(key):
            slot = self.table[index]
            if slot is self.EMPTY:
                return None
            if slot is not self.DELETED and slot[0] == key:
                return slot[1]
        return None

    def delete(self, key):
        for index in self._probe_indexes(key):
            slot = self.table[index]
            if slot is self.EMPTY:
                return False
            if slot is not self.DELETED and slot[0] == key:
                self.table[index] = self.DELETED
                return True
        return False


if __name__ == "__main__":
    items = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print("Linear 23:", linear_search(items, 23))
    print("Binary iterative 23:", binary_search_iterative(items, 23))
    print("Binary recursive 23:", binary_search_recursive(items, 23))
    print("Binary missing 30:", binary_search_iterative(items, 30))

    chained = ChainedHashTable()
    chained.insert("cat", 1)
    chained.insert("dog", 2)
    print("Chained cat:", chained.search("cat"))
    chained.delete("cat")
    print("Chained cat after delete:", chained.search("cat"))

    for probe in ("linear", "quadratic"):
        table = OpenAddressingHashTable(probe=probe)
        for key in (42, 52, 62, 72):
            table.insert(key, key * 10)
        print(f"{probe.title()} 62:", table.search(62))
