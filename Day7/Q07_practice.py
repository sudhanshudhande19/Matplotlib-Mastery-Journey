# xport the same figure in three different formats — PNG, PDF, and SVG — using fig.savefig().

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

fig, ax = plt.subplots(figsize=(6, 4))
x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), color="#38bdf8", linewidth=2, label="sin(x)")
ax.plot(x, np.cos(x), color="#2ea44f", linewidth=2, label="cos(x)")

ax.set_title("Q7 — Exporting to Multiple Formats", color="#2ea44f", fontweight="bold")
ax.legend(facecolor="#161b22", edgecolor="#374151", labelcolor="#e5e7eb")
ax.grid(alpha=0.3)

# Export the SAME figure object in three different formats
fig.savefig("Day7/Output/Day7_q7.png", dpi=150, bbox_inches="tight")   # raster, best for web/README
fig.savefig("Day7/Output/Day7_q7.pdf", bbox_inches="tight")            # vector, best for print/reports
fig.savefig("Day7/Output/Day7_q7.svg", bbox_inches="tight")            # vector, best for web + scaling

plt.close(fig)
print("Exported Day7_q7.png, Day7_q7.pdf, and Day7_q7.svg")