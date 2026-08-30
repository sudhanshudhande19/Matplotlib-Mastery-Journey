# 🇬🇧 Create a stacked bar chart showing monthly expenses (rent, food, travel) across 3 months.
import matplotlib.pyplot as plt
import numpy as np

months = ["January", "February", "March"]
rent = [12000, 12000, 12000]
food = [5500, 6200, 5800]
travel = [2000, 3500, 1800]

x = np.arange(len(months))

fig, ax = plt.subplots(figsize=(7, 5))
ax.bar(x, rent, label="Rent", color="#2ea44f")
ax.bar(x, food, bottom=rent, label="Food", color="#38bdf8")
ax.bar(x, travel, bottom=np.array(rent) + np.array(food), label="Travel", color="#facc15")

ax.set_title("Monthly Expenses (Stacked) — Rent, Food, Travel", fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (₹)")
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.legend()
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("Day3/Output/Day3_q6.png", dpi=150, bbox_inches="tight")
plt.show()