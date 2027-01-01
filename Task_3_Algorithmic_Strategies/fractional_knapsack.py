# Fractional Knapsack using a Greedy Algorithm

items = [
    {"weight": 10, "value": 60},
    {"weight": 20, "value": 100},
    {"weight": 30, "value": 120}
]
capacity = 50
# Calculate value-to-weight ratio
for item in items:
    item["ratio"] = item["value"] / item["weight"]
# Sort items by highest ratio first
items.sort(key=lambda x: x["ratio"], reverse=True)
total_value = 0
remaining_capacity = capacity
print("Fractional Knapsack Problem")
print("Maximum Capacity:", capacity)
for item in items:
    if remaining_capacity == 0:
        break
    if item["weight"] <= remaining_capacity:
        # Take the whole item
        total_value += item["value"]
        remaining_capacity -= item["weight"]
        print("Took whole item:", item)
    else:
        # Take only the fraction that fits
        fraction = remaining_capacity / item["weight"]
        total_value += item["value"] * fraction
        print("Took fraction:", round(fraction, 2))
        remaining_capacity = 0
print("Maximum Value:", total_value)
# Compare with exact 0/1 Knapsack using brute force
best_01_value = 0
for mask in range(1 << len(items)):
    weight = 0
    value = 0
    for i in range(len(items)):
        if mask & (1 << i):
            weight += items[i]["weight"]
            value += items[i]["value"]
    if weight <= capacity:
        best_01_value = max(best_01_value, value)
print("Best 0/1 Knapsack Value:", best_01_value)