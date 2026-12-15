# Create a figure with multiple OO-style subplots and save the entire dashboard as a single high-resolution image file.
import matplotlib.pyplot as plt
import numpy as np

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

x = np.linspace(0, 10, 100)
categories = ["Math", "Physics", "Chem", "CS"]
values = [78, 85, 62, 92]
rng = np.random.default_rng(5)
scores = rng.normal(70, 10, 200)

# ---- Fully OO approach: fig + array of axes ----
fig, ax = plt.subplots(2, 2, figsize=(9, 7))

ax[0, 0].plot(x, np.sin(x), color=GREEN, linewidth=2)
ax[0, 0].set_title("Line", color="#e5e7eb", fontsize=11)

ax[0, 1].bar(categories, values, color=BLUE)
ax[0, 1].set_title("Bar", color="#e5e7eb", fontsize=11)

ax[1, 0].scatter(rng.normal(5, 1.5, 60), rng.normal(5, 1.5, 60), color=YELLOW, s=30, alpha=0.85)
ax[1, 0].set_title("Scatter", color="#e5e7eb", fontsize=11)

ax[1, 1].hist(scores, bins=15, color=PURPLE)
ax[1, 1].set_title("Histogram", color="#e5e7eb", fontsize=11)

fig.suptitle("Q9 — OO Multi-Subplot Dashboard", color=GREEN, fontweight="bold", fontsize=15)
fig.tight_layout()

# High-resolution single export of the whole dashboard
fig.savefig("Day7/Output/Day7_q9.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Saved Day7_q9.png (high-res, dpi=300)")