# Recreate a real-world bar chart (e.g., product sales) fully using the OO approach, including custom colors and data labels.

import matplotlib.pyplot as plt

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

GREEN, BLUE, YELLOW, PURPLE = "#2ea44f", "#38bdf8", "#facc15", "#a78bfa"

products = ["Product A", "Product B", "Product C", "Product D"]
sales = [320, 280, 410, 260]
colors = [GREEN, BLUE, YELLOW, PURPLE]

# ---- Fully OO approach ----
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(products, sales, color=colors, edgecolor="#0d1117")

ax.set_title("Q8 — Product Sales (OO Approach)", color=GREEN, fontweight="bold")
ax.set_xlabel("Product")
ax.set_ylabel("Units Sold")
ax.grid(axis="y", alpha=0.3)

# Data labels using ax.bar_label (OO way)
ax.bar_label(bars, padding=3, color="#e5e7eb", fontweight="bold")

fig.tight_layout()
fig.savefig("Day7/Output/Day7_q8.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Saved Day7_q8.png")