# Compare a stack plot vs a regular multi-line plot on the same data — discuss when each is more appropriate.


import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.facecolor": "#0d1117", "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151", "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb", "xtick.color": "#9ca3af", "ytick.color": "#9ca3af",
    "grid.color": "#1f2933", "font.size": 10,
})
GREEN, BLUE, YELLOW = "#2ea44f", "#38bdf8", "#facc15"

weeks = ["W1", "W2", "W3", "W4", "W5"]
a = [10, 14, 12, 18, 16]
b = [8, 9, 11, 10, 13]
c = [5, 6, 7, 6, 8]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

# Stack plot version
ax1.stackplot(weeks, a, b, c, labels=["A", "B", "C"], colors=[GREEN, BLUE, YELLOW], alpha=0.9)
ax1.set_title("Stack Plot", color=GREEN, fontweight="bold")
ax1.legend(loc="upper left", facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax1.set_ylabel("Value")

# Multi-line plot version (same data)
ax2.plot(weeks, a, color=GREEN, marker="o", label="A")
ax2.plot(weeks, b, color=BLUE, marker="o", label="B")
ax2.plot(weeks, c, color=YELLOW, marker="o", label="C")
ax2.set_title("Multi-Line Plot", color=GREEN, fontweight="bold")
ax2.legend(facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax2.grid(alpha=0.3)

fig.suptitle("Q6 — Stack Plot vs Multi-Line Plot (Same Data)", color="#e5e7eb", fontsize=13, fontweight="bold")
plt.tight_layout()
fig.savefig("Day8/Output/Day8_q6.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q6 done")