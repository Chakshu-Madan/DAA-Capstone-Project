def knapsack_01(parcels, capacity):
    """
    Solve 0/1 Knapsack using bottom-up Dynamic Programming.
    Returns selected parcels, maximum value, total weight and DP table.
    Weights must be positive integers for this table-based implementation.
    """
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if any(not isinstance(p["weight"], int) or p["weight"] <= 0 for p in parcels):
        raise ValueError("Parcel weights must be positive integers.")

    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for current_capacity in range(capacity + 1):
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            if weight <= current_capacity:
                include_value = value + dp[i - 1][current_capacity - weight]
                dp[i][current_capacity] = max(
                    dp[i][current_capacity], include_value
                )

    selected = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            remaining_capacity -= parcel["weight"]

    selected.reverse()
    total_weight = sum(p["weight"] for p in selected)
    maximum_value = dp[n][capacity]

    return selected, maximum_value, total_weight, dp
