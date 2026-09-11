# Create a real-world temperature chart and annotate multiple points (e.g., "Heatwave Day", "Coldest Day") with arrows.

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
    "font.size": 11,
})

GREEN, YELLOW, RED = "#2ea44f", "#facc15", "#f87171"

# ---- Real-world style data: 30 days of temperature (°C) ----
days = np.arange(1, 31)
np.random.seed(21)
temps = 30 + 5 * np.sin(np.linspace(0, 3.14, 30)) + np.random.normal(0, 1.5, 30)
temps[18] = 42.5   
temps[5] = 14.0    

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(days, temps, color=GREEN, linewidth=2, marker="o", markersize=4)


hot_idx = np.argmax(temps)
ax.annotate(
    "Heatwave Day",
    xy=(days[hot_idx], temps[hot_idx]),
    xytext=(days[hot_idx] - 6, temps[hot_idx] + 4),
    arrowprops=dict(color=RED, arrowstyle="->", lw=2),
    color=RED, fontweight="bold", fontsize=11
)


cold_idx = np.argmin(temps)
ax.annotate(
    "Coldest Day",
    xy=(days[cold_idx], temps[cold_idx]),
    xytext=(days[cold_idx] + 3, temps[cold_idx] - 4),
    arrowprops=dict(color=YELLOW, arrowstyle="->", lw=2),
    color=YELLOW, fontweight="bold", fontsize=11
)

ax.set_title("Q9 — Monthly Temperature Trend with Annotations", color=GREEN, fontweight="bold")
ax.set_xlabel("Day of Month")
ax.set_ylabel("Temperature (°C)")
ax.grid(alpha=0.3, linestyle="--")

plt.tight_layout()
plt.savefig("Day6/Output/Day6_q9.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q9 done")
