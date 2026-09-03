# Create an irregular subplot layout using plt.subplot2grid() or gridspec — e.g., one large plot on top and two smaller plots below.


import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec

plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})

GREEN = "#2ea44f"
BLUE = "#38bdf8"
YELLOW = "#facc15"

# ---- Data ----
x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-x / 12)

categories = ["Mon", "Tue", "Wed", "Thu", "Fri"]
values1 = [4, 6, 5, 8, 7]

np.random.seed(3)
scores = np.random.normal(70, 10, 150)

# ---- GridSpec Layout: 2 rows, 2 cols -> top row spans both columns ----
fig = plt.figure(figsize=(9, 7))
gs = GridSpec(2, 2, figure=fig, height_ratios=[1.3, 1])

ax_top = fig.add_subplot(gs[0, :])       # big plot on top (spans both columns)
ax_bottom_left = fig.add_subplot(gs[1, 0])   # small plot bottom-left
ax_bottom_right = fig.add_subplot(gs[1, 1])  # small plot bottom-right

# Top: big line plot
ax_top.plot(x, y, color=GREEN, linewidth=2.5)
ax_top.set_title("Big Plot — Damped Sine Wave", color=GREEN, fontweight="bold")
ax_top.grid(alpha=0.3)

# Bottom-left: small bar chart
ax_bottom_left.bar(categories, values1, color=BLUE)
ax_bottom_left.set_title("Small Plot 1 — Bar", color="#e5e7eb", fontsize=10)

# Bottom-right: small histogram
ax_bottom_right.hist(scores, bins=15, color=YELLOW)
ax_bottom_right.set_title("Small Plot 2 — Histogram", color="#e5e7eb", fontsize=10)

fig.suptitle("Day 5 — Q8: Irregular Layout using GridSpec", color=GREEN, fontweight="bold", fontsize=14)
plt.tight_layout()
plt.savefig("Day5/Output/Day5_q8.png", dpi=190, bbox_inches="tight")
