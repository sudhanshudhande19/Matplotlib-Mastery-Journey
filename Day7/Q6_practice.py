# Save a figure with bbox_inches='tight' and compare it (visually/file-wise) to saving without that paramete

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


def make_figure():
    """Helper to rebuild the same figure fresh each time (a saved/closed
    figure can't be reused, so this avoids duplicating the plotting code)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    categories = ["Product A", "Product B", "Product C", "Product D — Extra Long Name"]
    values = [120, 95, 140, 80]
    ax.bar(categories, values, color=["#2ea44f", "#38bdf8", "#facc15", "#a78bfa"])
    ax.set_title("Q6 — bbox_inches Comparison", color="#2ea44f", fontweight="bold")
    ax.set_ylabel("Sales (units)")
    ax.tick_params(axis="x", rotation=25)
    return fig


# ---- Version 1: default save (no bbox_inches) ----
fig1 = make_figure()
fig1.savefig("Day7/Output/Day7_q6.png", dpi=150)
plt.close(fig1)

# ---- Version 2: save with bbox_inches='tight' ----
fig2 = make_figure()
fig2.savefig("Day7/Output/Day7_q6.png", dpi=150, bbox_inches="tight")
plt.close(fig2)

print("Saved both versions: Day7_q6_without_tight.png and Day7_q6_with_tight.png")