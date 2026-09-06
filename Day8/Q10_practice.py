# Create your own real-life stack plot — e.g., your weekly expenses breakdown (rent, food, travel, savings) over a month.

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.facecolor": "#0d1117", "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151", "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb", "xtick.color": "#9ca3af", "ytick.color": "#9ca3af",
    "grid.color": "#1f2933", "font.size": 11,
})
GREEN, BLUE, YELLOW, RED = "#2ea44f", "#38bdf8", "#facc15", "#f87171"

weeks = ["Week 1", "Week 2", "Week 3", "Week 4"]
rent    = [8000, 8000, 8000, 8000]
food    = [1500, 1800, 1400, 2000]
travel  = [600, 900, 500, 1200]
savings = [1000, 800, 1200, 700]

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.stackplot(weeks, rent, food, travel, savings,
             labels=["Rent", "Food", "Travel", "Savings"],
             colors=[RED, YELLOW, BLUE, GREEN], alpha=0.9)

ax.set_title("Q10 — Monthly Expense Breakdown (Weekly)", color=GREEN, fontweight="bold")
ax.set_xlabel("Week")
ax.set_ylabel("Amount (₹)")
ax.legend(loc="upper left", facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax.grid(alpha=0.3)

plt.tight_layout()
fig.savefig("Day8/Output/Day8_q10.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q10 done")