"""
Task 2: Pythagoras Tree fractal using recursion and matplotlib.
The user specifies the recursion level via a command-line argument.
"""

import math
import argparse
import matplotlib.pyplot as plt
import matplotlib.lines as mlines


def draw_pythagoras_tree(
    ax,
    x: float,
    y: float,
    angle: float,
    length: float,
    level: int,
    max_level: int,
) -> None:
    """
    Recursively collect line segments for a Pythagoras tree.

    :param ax: matplotlib Axes to draw on
    :param x: X coordinate of the branch start
    :param y: Y coordinate of the branch start
    :param angle: Drawing angle in degrees (0 = right, 90 = up)
    :param length: Length of the current branch
    :param level: Remaining recursion depth
    :param max_level: Total depth (used for colour gradient)
    """
    if level == 0:
        return

    x2 = x + length * math.cos(math.radians(angle))
    y2 = y + length * math.sin(math.radians(angle))

    # Colour: deep brown for trunk, green for tips
    ratio = (max_level - level) / max_level
    color = (0.36 + 0.4 * ratio, 0.20 + 0.5 * ratio, 0.05)

    ax.plot([x, x2], [y, y2], color=color, linewidth=max(0.5, level * 0.5))

    new_length = length * math.cos(math.radians(45))

    # Left branch: rotate +45°
    draw_pythagoras_tree(ax, x2, y2, angle + 45, new_length, level - 1, max_level)
    # Right branch: rotate −45°
    draw_pythagoras_tree(ax, x2, y2, angle - 45, new_length, level - 1, max_level)


def main():
    parser = argparse.ArgumentParser(description="Pythagoras Tree fractal")
    parser.add_argument(
        "level",
        type=int,
        nargs="?",
        default=7,
        help="Recursion level (default: 7)",
    )
    args = parser.parse_args()

    level = args.level
    if level < 1:
        print("Level must be at least 1.")
        return

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor("white")
    fig.canvas.manager.set_window_title(f"Pythagoras Tree — level {level}")

    # Trunk starts at the bottom-centre, growing upward (90°)
    draw_pythagoras_tree(ax, x=0, y=-2.8, angle=90, length=1.0, level=level, max_level=level)

    ax.autoscale_view()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
