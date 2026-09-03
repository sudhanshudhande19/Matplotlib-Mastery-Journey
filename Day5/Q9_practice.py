# Create a real-world sports dashboard: plot a cricket team's last 5 match scores (bar), run rate over an innings (line), and win/loss ratio (pie) together as subplots.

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
    "font.size": 10,
})

GREEN, BLUE, YELLOW, PURPLE, RED = "#2ea44f", "#38bdf8", "#facc15", "#a78bfa", "#f87171"

matches = ["Match 1", "Match 2", "Match 3", "Match 4", "Match 5"]
scores = [156, 189, 142, 201, 175]

overs = np.arange(1, 21)
run_rate = np.clip(np.cumsum(np.random.default_rng(3).normal(8.5, 2.0, 20)) / overs, 4, 12)

results = [7, 3] 
result_labels = ["Wins", "Losses"]


fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 3, 1)
ax2 = fig.add_subplot(1, 3, 2)
ax3 = fig.add_subplot(1, 3, 3)


ax1.bar(matches, scores, color=[GREEN, BLUE, YELLOW, PURPLE, RED])
ax1.set_title("Last 5 Match Scores", color=GREEN, fontweight="bold")
ax1.set_ylabel("Runs")
ax1.tick_params(axis="x", rotation=30)


ax2.plot(overs, run_rate, color=BLUE, marker="o", markersize=4, linewidth=2)
ax2.set_title("Run Rate Over Innings", color=GREEN, fontweight="bold")
ax2.set_xlabel("Over")
ax2.set_ylabel("Run Rate")
ax2.grid(alpha=0.3)


ax3.pie(results, labels=result_labels, autopct="%1.0f%%",
        colors=[GREEN, RED], textprops={"color": "#e5e7eb"}, startangle=90)
ax3.set_title("Win / Loss Ratio (Last 10 Matches)", color=GREEN, fontweight="bold")

fig.suptitle("Q9 — Cricket Team Performance Dashboard", color="#e5e7eb", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("Day5/Output/Day5_q9.png", dpi=190, bbox_inches="tight")
plt.show()

