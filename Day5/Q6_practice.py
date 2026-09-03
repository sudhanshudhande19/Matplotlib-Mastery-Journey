# Create subplots with shared x-axis (sharex=True) — plot temperature and humidity of the same days on two stacked subplots.

import matplotlib.pyplot as plt
import numpy as np

# ---- Data: temperature and humidity for the same 10 days ----
days = np.arange(1, 11)
temperature = [31, 33, 32, 35, 36, 34, 30, 29, 31, 33] 
humidity = [65, 60, 62, 55, 50, 58, 70, 75, 68, 61]        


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

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)

ax1.plot(days, temperature, color="#f87171", marker="o", linewidth=2)
ax1.set_ylabel("Temperature (°C)")
ax1.set_title("Q6 — Temperature & Humidity (Shared X-Axis)", color="#2ea44f", fontweight="bold")
ax1.grid(alpha=0.3)

ax2.plot(days, humidity, color="#38bdf8", marker="s", linewidth=2)
ax2.set_ylabel("Humidity (%)")
ax2.set_xlabel("Day")
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("Day5/Output/Day5_q6.png", dpi=190, bbox_inches="tight")
plt.show()