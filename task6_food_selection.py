"""
Task 6: Greedy algorithm and dynamic programming for food selection
to maximise total calories within a given budget.
"""

items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: dict, budget: int) -> tuple[list[str], int]:
    """
    Select food items greedily by best calories-per-cost ratio,
    without exceeding the budget.

    Returns (selected_items, total_calories).
    """
    # Sort by calories/cost ratio descending
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True,
    )

    selected = []
    total_calories = 0
    remaining = budget

    for name, info in sorted_items:
        if info["cost"] <= remaining:
            selected.append(name)
            total_calories += info["calories"]
            remaining -= info["cost"]

    return selected, total_calories


def dynamic_programming(items: dict, budget: int) -> tuple[list[str], int]:
    """
    Find the optimal set of food items to maximise calories within the budget
    using 0/1 knapsack dynamic programming.

    Returns (selected_items, total_calories).
    """
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]
    n = len(names)

    # dp[i][w] = max calories using first i items with budget w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        c, cal = costs[i - 1], calories[i - 1]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if c <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - c] + cal)

    # Backtrack to find selected items
    selected = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= costs[i - 1]

    return selected, dp[n][budget]


if __name__ == "__main__":
    budget = 100

    greedy_items, greedy_cal = greedy_algorithm(items, budget)
    print(f"Budget: {budget}")
    print(f"\nGreedy algorithm:")
    print(f"  Items:    {greedy_items}")
    print(f"  Calories: {greedy_cal}")

    dp_items, dp_cal = dynamic_programming(items, budget)
    print(f"\nDynamic programming:")
    print(f"  Items:    {dp_items}")
    print(f"  Calories: {dp_cal}")
