# Rebuild your own real-life plot from an earlier day (e.g., Day 6's savings chart) fully using the OO approach, and save it as a polished final image.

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

GREEN, YELLOW = "#2ea44f", "#facc15"

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
savings = [1200, 1400, 1100, 1600, 1900, 1750,
           2100, 1950, 2300, 2000, 2500, 2700]

# ---- Fully OO approach ----
fig, ax = plt.subplots(figsize=(8, 4.8))
ax.plot(months, savings, color=GREEN, marker="o", linewidth=2)

ax.set_title("Q10 — Monthly Savings Over a Year (OO Approach)", color=GREEN, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Savings (₹)")
ax.grid(linestyle="--", alpha=0.3)

# Annotate peak and dip using ax.annotate (OO way)
peak_idx = int(np.argmax(savings))
dip_idx = int(np.argmin(savings))

ax.annotate("Highest Savings", xy=(months[peak_idx], savings[peak_idx]),
            xytext=(peak_idx - 2, savings[peak_idx] + 250),
            arrowprops=dict(color=YELLOW, arrowstyle="->"),
            color=YELLOW, fontweight="bold")

ax.annotate("Lowest Savings", xy=(months[dip_idx], savings[dip_idx]),
            xytext=(dip_idx + 0.5, savings[dip_idx] - 350),
            arrowprops=dict(color="#f87171", arrowstyle="->"),
            color="#f87171", fontweight="bold")

fig.tight_layout()
fig.savefig("Day7/Output/Day7_q10.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Saved Day7_q10.png")