# Create a stack plot with transparency (alpha) and gridlines for a more polished, presentation-ready look.

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.facecolor": "#0d1117", "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151", "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb", "xtick.color": "#9ca3af", "ytick.color": "#9ca3af",
    "grid.color": "#1f2933", "font.size": 11,
})
GREEN, BLUE, YELLOW, PURPLE = "#2ea44f", "#38bdf8", "#facc15", "#a78bfa"

days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
task_a = [3, 4, 3.5, 5, 4, 2, 1]
task_b = [2, 2.5, 3, 2, 3, 4, 3]
task_c = [1, 1.5, 1, 1.5, 2, 3, 4]

fig, ax = plt.subplots(figsize=(7.5, 4.5))
ax.stackplot(days, task_a, task_b, task_c,
             labels=["Deep Work", "Meetings", "Learning"],
             colors=[GREEN, BLUE, PURPLE], alpha=0.75)

ax.set_title("Q9 — Polished Stack Plot (alpha + gridlines)", color=GREEN, fontweight="bold")
ax.set_xlabel("Day")
ax.set_ylabel("Hours")
ax.legend(loc="upper right", facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax.grid(True, linestyle="--", alpha=0.35)

plt.tight_layout()
fig.savefig("Day8/Output/Day8_q9.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q9 done")