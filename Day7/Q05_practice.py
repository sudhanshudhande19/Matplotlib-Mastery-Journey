# Save a figure created with the OO approach using fig.savefig() and set a custom dpi.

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
})

# ---- OO approach ----
fig, ax = plt.subplots(figsize=(6, 4))

x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), color="#2ea44f", linewidth=2)

ax.set_title("Q5 — Saving Figure with Custom DPI", color="#2ea44f", fontweight="bold")
ax.set_xlabel("x")
ax.set_ylabel("sin(x)")
ax.grid(alpha=0.3)

# Save using fig.savefig() with a custom dpi (higher = sharper, larger file)
fig.savefig("Day7/Output/Day7_q5.png", dpi=200)
plt.close(fig)

print("Saved Day7_q5.png with dpi=200")