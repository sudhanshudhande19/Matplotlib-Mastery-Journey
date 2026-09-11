# Create your own real-life plot (e.g., your monthly savings over a year) fully styled — custom style sheet, gridlines, annotated peak/dip, and custom tick labels.


import matplotlib.pyplot as plt
import numpy as np

# ---- Apply a built-in style sheet ----
plt.style.use("dark_background")

GREEN, BLUE, YELLOW = "#2ea44f", "#38bdf8", "#facc15"

# ---- Real-life style data: monthly savings over a year (in ₹ thousands) ----
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
savings = [4.5, 5.2, 3.8, 6.1, 7.0, 5.5, 4.0, 8.3, 6.8, 7.5, 5.0, 9.2]

x = np.arange(len(months))

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.plot(x, savings, color=BLUE, linewidth=2.5, marker="o", markersize=6)


ax.set_xticks(x)
ax.set_xticklabels(months)


ax.grid(True, linestyle="--", color="gray", alpha=0.35)


peak_idx = int(np.argmax(savings))
ax.annotate(
    f"Peak: ₹{savings[peak_idx]}k",
    xy=(x[peak_idx], savings[peak_idx]),
    xytext=(x[peak_idx] - 2, savings[peak_idx] + 1),
    arrowprops=dict(color=GREEN, arrowstyle="->", lw=2),
    color=GREEN, fontweight="bold", fontsize=11
)


dip_idx = int(np.argmin(savings))
ax.annotate(
    f"Dip: ₹{savings[dip_idx]}k",
    xy=(x[dip_idx], savings[dip_idx]),
    xytext=(x[dip_idx] + 1, savings[dip_idx] - 1.5),
    arrowprops=dict(color=YELLOW, arrowstyle="->", lw=2),
    color=YELLOW, fontweight="bold", fontsize=11
)

ax.set_title("Q10 — My Monthly Savings Over the Year", color=GREEN, fontweight="bold", fontsize=14)
ax.set_xlabel("Month")
ax.set_ylabel("Savings (₹ thousands)")

plt.tight_layout()
plt.savefig("Day6/Output/Day6_q10.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q10 done")
