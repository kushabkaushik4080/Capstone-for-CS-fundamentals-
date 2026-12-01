def solve_knapsack_dp(parcels, capacity):
    """Return selected parcels and maximum value using 0/1 Knapsack DP."""
    n = len(parcels)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        parcel = parcels[i - 1]
        for current_weight in range(capacity + 1):
            dp[i][current_weight] = dp[i - 1][current_weight]
            if parcel.weight <= current_weight:
                candidate = parcel.value + dp[i - 1][current_weight - parcel.weight]
                dp[i][current_weight] = max(dp[i][current_weight], candidate)

    selected = []
    remaining = capacity
    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i - 1][remaining]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            remaining -= parcel.weight

    selected.reverse()
    return selected, dp[n][capacity]
