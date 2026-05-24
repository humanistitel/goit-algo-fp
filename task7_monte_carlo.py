"""
Task 7: Monte Carlo simulation for rolling two dice.
Compares simulated probabilities to analytical values.
"""

import random
import matplotlib.pyplot as plt


ANALYTICAL = {
    2:  1/36,
    3:  2/36,
    4:  3/36,
    5:  4/36,
    6:  5/36,
    7:  6/36,
    8:  5/36,
    9:  4/36,
    10: 3/36,
    11: 2/36,
    12: 1/36,
}


def simulate_dice(num_rolls: int = 1_000_000) -> dict[int, float]:
    """
    Simulate rolling two dice `num_rolls` times.
    Returns a dict of {sum: probability}.
    """
    counts = {s: 0 for s in range(2, 13)}
    for _ in range(num_rolls):
        roll = random.randint(1, 6) + random.randint(1, 6)
        counts[roll] += 1
    return {s: counts[s] / num_rolls for s in counts}


def print_table(simulated: dict[int, float]):
    print(f"{'Sum':>4} | {'Analytical':>12} | {'Simulated':>12} | {'Diff':>8}")
    print("-" * 46)
    for s in range(2, 13):
        a = ANALYTICAL[s]
        m = simulated[s]
        print(f"{s:>4} | {a*100:>10.2f}% | {m*100:>10.2f}% | {abs(a-m)*100:>6.4f}%")


def plot_results(simulated: dict[int, float]):
    sums = list(range(2, 13))
    analytical_vals = [ANALYTICAL[s] * 100 for s in sums]
    simulated_vals = [simulated[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    bars1 = ax.bar([i - width / 2 for i in x], analytical_vals, width,
                   label="Analytical", color="steelblue")
    bars2 = ax.bar([i + width / 2 for i in x], simulated_vals, width,
                   label="Monte Carlo", color="tomato", alpha=0.8)

    ax.set_xlabel("Sum of two dice")
    ax.set_ylabel("Probability (%)")
    ax.set_title("Dice Roll Probabilities: Analytical vs Monte Carlo")
    ax.set_xticks(list(x))
    ax.set_xticklabels(sums)
    ax.legend()

    for bar in bars1:
        ax.annotate(
            f"{bar.get_height():.2f}%",
            xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=7,
        )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    NUM_ROLLS = 1_000_000
    print(f"Simulating {NUM_ROLLS:,} rolls of two dice...\n")

    simulated = simulate_dice(NUM_ROLLS)
    print_table(simulated)
    plot_results(simulated)
