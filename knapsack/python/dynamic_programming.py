def knapsack_01(values, weights, capacity):
    # dp[c] = best value achievable using processed items and capacity c
    dp = [0] * (capacity + 1)
    for value, weight in zip(values, weights):
        for c in range(capacity, weight - 1, -1):  # descending prevents reuse
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]

if __name__ == "__main__":
    print(knapsack_01([60, 100, 120], [10, 20, 30], 50))  # 220
