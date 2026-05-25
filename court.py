import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Arc


def draw_court(ax=None, color="black", lw=2):
    if ax is None:
        ax = plt.gca()

    hoop = plt.Circle((0, 0), radius=7.5, linewidth=lw, color=color, fill=False)
    backboard = patches.Rectangle((-30, -7.5), 60, -1, linewidth=lw, color=color)

    outer_box = patches.Rectangle((-80, -47.5), 160, 190, linewidth=lw, color=color, fill=False)
    inner_box = patches.Rectangle((-60, -47.5), 120, 190, linewidth=lw, color=color, fill=False)

    top_free_throw = Arc((0, 142.5), 120, 120, theta1=0, theta2=180, linewidth=lw, color=color)
    bottom_free_throw = Arc((0, 142.5), 120, 120, theta1=180, theta2=0, linewidth=lw, color=color, linestyle="dashed")

    restricted = Arc((0, 0), 80, 80, theta1=0, theta2=180, linewidth=lw, color=color)

    corner_three_a = patches.Rectangle((-220, -47.5), 0, 140, linewidth=lw, color=color)
    corner_three_b = patches.Rectangle((220, -47.5), 0, 140, linewidth=lw, color=color)
    three_arc = Arc((0, 0), 475, 475, theta1=22, theta2=158, linewidth=lw, color=color)

    elements = [
        hoop, backboard, outer_box, inner_box,
        top_free_throw, bottom_free_throw, restricted,
        corner_three_a, corner_three_b, three_arc,
    ]
    for el in elements:
        ax.add_patch(el)

    ax.set_xlim(-250, 250)
    ax.set_ylim(-47.5, 280)
    ax.set_aspect("equal")
    ax.axis("off")

    return ax
