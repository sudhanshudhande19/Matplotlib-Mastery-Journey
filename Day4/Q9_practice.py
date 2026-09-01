# 🇬🇧 Plot a scatter chart of car speed vs fuel efficiency (mileage) — real-world automobile data.


import matplotlib.pyplot as plt
import numpy as np


np.random.seed(21)

speed = np.random.uniform(20, 140, 60) 


efficiency = 20 - 0.0035 * (speed - 65) ** 2 + np.random.normal(0, 1.2, 60)
efficiency = np.clip(efficiency, 4, 22)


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

fig, ax = plt.subplots(figsize=(7, 5))

sc = ax.scatter(speed, efficiency, c=efficiency, cmap="viridis", s=55, alpha=0.9,
                 edgecolors="#0d1117", linewidth=0.6)

ax.set_title("Q9 — Car Speed vs Fuel Efficiency", color="#2ea44f", fontweight="bold")
ax.set_xlabel("Speed (km/h)")
ax.set_ylabel("Fuel Efficiency (km/l)")
ax.grid(alpha=0.3)

cbar = fig.colorbar(sc, ax=ax)
cbar.set_label("Fuel Efficiency (km/l)", color="#9ca3af")
cbar.ax.yaxis.set_tick_params(color="#9ca3af")
cbar.outline.set_edgecolor("#374151")
plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color="#9ca3af")

plt.tight_layout()
plt.savefig("Day4/Output/Day4_q9.png", dpi=190, bbox_inches="tight")
plt.close()

print("Saved Day4_scatter_q9.png")