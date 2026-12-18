from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


folder = Path(__file__).resolve().parent / "assets"
navy = "#172744"
muted = "#445572"
blue = "#214cc6"
cards = [
    ("Fibre supply", "Farm-grown wood or other mill-approved\nfeedstock. Separate from the launch grove."),
    ("Pulp", "Debark, chip and free the fibres. Wash,\nscreen and prepare the pulp furnish."),
    ("Colour in stock", "Add soluble dye, pigment dispersion or\na blend, as declared by the mill."),
    ("Writing sheets", "Form the web, press, dry and finish.\nCheck colour, grain, caliper and pen fit."),
    ("Sewn hardcover", "Cut grain-correct sheets, fold and sew.\nWrap a rigid case and attach the block."),
    ("Pen and package", "Test the capped Sakura 08. Fit a paper\ncradle, retail sleeve and transit mailer."),
]

fig = plt.figure(figsize=(12, 6.0), dpi=170, facecolor="white")
ax = fig.add_axes((0, 0, 1, 1))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.text(.055, .915, "From fibre to the cobalt notebook", color=navy, fontsize=26, weight="bold")
ax.text(.057, .852, "The mill supplies the writing stock. The Bengaluru binder makes the notebook.", color=muted, fontsize=12)

width, height = .27, .225
positions = [(.055, .51), (.365, .51), (.675, .51), (.675, .19), (.365, .19), (.055, .19)]
connections = []
for n, ((name, detail), (x, y)) in enumerate(zip(cards, positions), 1):
    ax.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0.010,rounding_size=.02", fc="#eef4ff" if n >= 4 else "#f6f8fc", ec="#d5dff0", lw=1.05))
    ax.text(x + .017, y + .166, f"{n}   {name}", color=blue if n >= 4 else navy, weight="bold", fontsize=14)
    ax.text(x + .017, y + .044, detail, color=muted, fontsize=10, linespacing=1.45)
    if n < len(cards):
        next_x, next_y = positions[n]
        if next_y < y:
            start = (x + width / 2, y - .018)
            end = (x + width / 2, next_y + height + .020)
        elif next_x > x:
            start = (x + width + .012, y + height / 2)
            end = (next_x - .012, y + height / 2)
        else:
            start = (x - .012, y + height / 2)
            end = (next_x + width + .012, y + height / 2)
        connections.append((start, end))

for start, end in connections:
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color=blue, lw=1.55))

ax.text(.057, .075, "The colour name alone does not establish mill chemistry. Keep the signed sheet and bound sample as your standard.", color=muted, fontsize=10)
fig.savefig(folder / "fibre-to-notebook-process.png")
