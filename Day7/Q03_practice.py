# Create a 2x2 subplot grid using the OO approach and confirm each ax[i][j] can be styled independently without ambiguity.

import matplotlib.pyplot as plt
import numpy as np

# ---- Theme (matches the rest of the repo) ----
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 10,
})

GREEN, BLUE, YELLOW, PURPLE = "#2ea44f", "#38bdf8", "#facc15", "#a78bfa"

# ---- OO approach: fig, ax grid ----
fig, ax = plt.subplots(2, 2, figsize=(9, 7))

# ax[0][0] -> Line plot, styled independently
x = np.linspace(0, 10, 100)
ax[0][0].plot(x, np.sin(x), color=GREEN, linewidth=2)
ax[0][0].set_title("ax[0][0] — Line Plot", color=GREEN, fontweight="bold")
ax[0][0].set_facecolor("#111827")          # different bg to prove independence
ax[0][0].grid(alpha=0.3)

# ax[0][1] -> Bar chart, styled independently
categories = ["A", "B", "C", "D"]
values = [23, 45, 12, 38]
ax[0][1].bar(categories, values, color=BLUE)
ax[0][1].set_title("ax[0][1] — Bar Chart", color=BLUE, fontweight="bold")
ax[0][1].tick_params(axis="x", rotation=20)  # only this subplot's ticks rotated

# ax[1][0] -> Scatter plot, styled independently
np.random.seed(5)
xs = np.random.normal(0, 1, 60)
ys = np.random.normal(0, 1, 60)
ax[1][0].scatter(xs, ys, color=YELLOW, s=30, alpha=0.8)
ax[1][0].set_title("ax[1][0] — Scatter Plot", color=YELLOW, fontweight="bold")
ax[1][0].set_xlabel("X")                   # only this subplot has an xlabel
ax[1][0].set_ylabel("Y")

# ax[1][1] -> Histogram, styled independently
data = np.random.normal(50, 10, 200)
ax[1][1].hist(data, bins=15, color=PURPLE, edgecolor="#0d1117")
ax[1][1].set_title("ax[1][1] — Histogram", color=PURPLE, fontweight="bold")
ax[1][1].spines["top"].set_visible(False)   # only this subplot hides top spine
ax[1][1].spines["right"].set_visible(False)

fig.suptitle("Q3 — 2x2 Subplot Grid (OO Approach) — Independent Styling", color="#e5e7eb", fontweight="bold", fontsize=14)
plt.tight_layout()
plt.savefig("Day7/Output/Day7_q3.png", dpi=190, bbox_inches="tight")


print("Saved Day7_q3.png")
print("Each ax[i][j] was styled with a DIFFERENT technique to prove independence:")
print(" - ax[0][0]: custom facecolor + grid")
print(" - ax[0][1]: rotated x-ticks only")
print(" - ax[1][0]: custom axis labels only")
print(" - ax[1][1]: hidden top/right spines only")
print("Saved Day7_q3.pn")
plt.show()
