# Plot your own real-life pie chart — e.g., how you spent your last 24 hours (sleep, screen time, study, other activities).
import matplotlib.pyplot as plt
import numpy as np


np.random.seed(9)

days = 28
sleep_hours = np.random.normal(6.5, 1.1, days)
sleep_hours = np.clip(sleep_hours, 3.5, 9.5)


focus_level = 2 + 0.85 * sleep_hours - 0.06 * (sleep_hours - 7.5) ** 2 + np.random.normal(0, 1.0, days)
focus_level = np.clip(focus_level, 1, 10)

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

ax.scatter(sleep_hours, focus_level, color="#a78bfa", s=60, alpha=0.85,
           edgecolors="#0d1117", linewidth=0.6)

ax.set_title("Q10 — Sleep Hours vs Next-Day Focus Level", color="#2ea44f", fontweight="bold")
ax.set_xlabel("Sleep Hours (previous night)")
ax.set_ylabel("Next-Day Focus / Productivity (1-10)")
ax.grid(alpha=0.3)

avg_sleep = sleep_hours.mean()
ax.axvline(avg_sleep, color="#facc15", linestyle="--", linewidth=1.5)
ax.text(avg_sleep + 0.1, ax.get_ylim()[1] * 0.95, f"Avg sleep: {avg_sleep:.1f} hrs",
        color="#facc15", fontweight="bold", va="top")

plt.tight_layout()
plt.savefig("Day4/Output/Day4_q10.png", dpi=190, bbox_inches="tight")
plt.close()

print("Saved Day4_scatter_q10.png")
print(f"Average sleep: {avg_sleep:.2f} hrs | Average focus: {focus_level.mean():.2f}/10")