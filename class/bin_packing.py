def first_fit_decreasing(items, bin_capacity):
    # Sort items in descending order
    sorted_items = sorted(items, reverse=True)
    bins = []  # Each element is a list of items in that bin

    for item in sorted_items:
        if item > bin_capacity:
            raise ValueError(f"Item {item} exceeds bin capacity {bin_capacity}")

        placed = False
        # Try placing the item in the first existing bin with enough room
        for b in bins:
            if sum(b) + item <= bin_capacity:
                b.append(item)
                placed = True
                break

        # If it didn't fit anywhere, open a new bin
        if not placed:
            bins.append([item])

    return bins


# Example usage
items = [7, 5, 6, 4, 3, 8, 2]
capacity = 10
packed_bins = first_fit_decreasing(items, capacity)

print(f"Minimum bins used: {len(packed_bins)}")
for idx, b in enumerate(packed_bins, 1):
    print(f"Bin {idx}: {b} (Total: {sum(b)}/{capacity})")
