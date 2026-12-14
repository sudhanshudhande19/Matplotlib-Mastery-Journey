# Plot a real-world stack plot showing energy consumption by source (solar, wind, coal, gas) over 12 months.

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.facecolor": "#0d1117", "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151", "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb", "xtick.color": "#9ca3af", "ytick.color": "#9ca3af",
    "grid.color": "#1f2933", "font.size": 10,
})
GREEN, BLUE, YELLOW, RED = "#2ea44f", "#38bdf8", "#facc15", "#f87171"

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
solar  = [10,12,15,20,25,30,32,30,25,18,12,9]
wind   = [15,14,13,12,11,10,9,10,12,14,16,17]
coal   = [30,28,27,25,22,20,18,20,22,26,29,31]
gas    = [20,19,18,17,16,15,14,15,16,18,19,21]

fig, ax = plt.subplots(figsize=(9, 5))
ax.stackplot(months, solar, wind, coal, gas,
             labels=["Solar", "Wind", "Coal", "Gas"],
             colors=[YELLOW, BLUE, "#6b7280", GREEN], alpha=0.9)

ax.set_title("Q8 — Energy Consumption by Source (12 Months)", color=GREEN, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Energy (GWh)")
ax.legend(loc="upper left", facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax.grid(alpha=0.3)
plt.xticks(rotation=30)

plt.tight_layout()
fig.savefig("Day8/Output/Day8_q8.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q8 done")