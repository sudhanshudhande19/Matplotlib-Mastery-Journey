# Create a stack plot with the baseline parameter set to 'wiggle' or 'sym' and observe how the shape changes.

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.facecolor": "#0d1117", "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151", "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb", "xtick.color": "#9ca3af", "ytick.color": "#9ca3af",
    "grid.color": "#1f2933", "font.size": 10,
})
GREEN, BLUE, YELLOW = "#2ea44f", "#38bdf8", "#facc15"

x = np.arange(10)
rng = np.random.default_rng(5)
y1 = rng.integers(5, 15, 10)
y2 = rng.integers(5, 15, 10)
y3 = rng.integers(5, 15, 10)

fig, axes = plt.subplots(1, 3, figsize=(13, 4.3))

for ax, baseline, title in zip(
    axes, ["zero", "wiggle", "sym"], ["baseline='zero' (default)", "baseline='wiggle'", "baseline='sym'"]
):
    ax.stackplot(x, y1, y2, y3, baseline=baseline, colors=[GREEN, BLUE, YELLOW], alpha=0.9)
    ax.set_title(title, color=GREEN, fontsize=11, fontweight="bold")
    ax.grid(alpha=0.3)

fig.suptitle("Q7 — Effect of the baseline Parameter", color="#e5e7eb", fontsize=13, fontweight="bold")
plt.tight_layout()
fig.savefig("Day8/Output/Day8_q7.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q7 done")