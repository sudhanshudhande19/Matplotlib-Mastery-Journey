# Add a legend to a stack plot using the labels parameter combined with ax.legend().

import matplotlib.pyplot as plt
import numpy as np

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

GREEN, BLUE, YELLOW = "#2ea44f", "#38bdf8", "#facc15"

# ---- Data: 3 categories over 5 time periods ----
time_periods = ["Period 1", "Period 2", "Period 3", "Period 4", "Period 5"]
category_a = [10, 14, 12, 18, 20]
category_b = [8, 9, 13, 11, 15]
category_c = [5, 7, 6, 9, 10]
colors = ['red','skyblue','gold']
label = ['Category A','Category B','Category C']
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.stackplot(time_periods, category_a, category_b, category_c,
             labels=label,
             colors=colors,)

ax.set_title("Q1 — Basic Stack Plot (3 Categories, 5 Time Periods)", color=GREEN, fontweight="bold")
ax.set_xlabel("Time Period")
ax.set_ylabel("Value")
ax.legend(loc="upper left", facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")

plt.tight_layout()
fig.savefig("Day8/Output/Day8_q3.png", dpi=150, bbox_inches="tight")
plt.close()

print("Saved Day8_q3.png")