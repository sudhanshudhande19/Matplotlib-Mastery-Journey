# 🇬🇧 Plot a histogram of daily screen time (in hours) recorded over a month — your own real-life tracked data.

import matplotlib.pyplot as plt
import numpy as np

# ---- Real-life style data: daily screen time (in hours) over 30 days ----
np.random.seed(7)
screen_time = np.round(np.random.normal(loc=5.5, scale=1.3, size=30), 1)
screen_time = np.clip(screen_time, 1.5, 9.5)  # keep values realistic (1.5 - 9.5 hrs)

# ---- Theme (matches the rest of the repo) ----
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

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.hist(screen_time, bins=8, color="#38bdf8", edgecolor="#0d1117", linewidth=1.2)

ax.set_title("Q10 — Daily Screen Time Over a Month", color="#2ea44f", fontweight="bold")
ax.set_xlabel("Screen Time (hours)")
ax.set_ylabel("Number of Days")
ax.grid(alpha=0.3)

# highlight average
avg = screen_time.mean()
ax.axvline(avg, color="#facc15", linestyle="--", linewidth=2)
ax.text(avg + 0.1, ax.get_ylim()[1] * 0.9, f"Avg: {avg:.1f} hrs", color="#facc15", fontweight="bold")

plt.tight_layout()
plt.savefig("Day3/Output/Day3_q19.png", dpi=190, bbox_inches="tight")
plt.close()

print("Data used (30 days):")
print(screen_time.tolist())
print(f"\nAverage screen time: {avg:.2f} hours/day")
plt.show()