weights = [2, 3, 4, 5, 9]
values = [3, 4, 5, 8, 10]
capacity = 10

n = len(weights)

# Create DP table
dp = [[0 for _ in range(capacity + 1)]
      for _ in range(n + 1)]

# Fill the DP table
for i in range(1, n + 1):
    for w in range(capacity + 1):

        if weights[i - 1] <= w:
            dp[i][w] = max(
                values[i - 1] + dp[i - 1][w - weights[i - 1]],
                dp[i - 1][w]
            )
        else:
            dp[i][w] = dp[i - 1][w]

# Display results
print("0/1 Knapsack Problem")
print("Maximum Capacity:", capacity)
print("Maximum Value:", dp[n][capacity])

# Find selected items
w = capacity
selected = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        selected.append(i)
        w -= weights[i - 1]

print("Selected Items:", selected)
print("Total Weight:",
      sum(weights[i - 1] for i in selected))
