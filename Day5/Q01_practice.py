# Create a figure with 1 row and 2 columns of subplots (plt.subplots(1, 2)) — plot a line chart on the left and a bar chart on the right.

import matplotlib.pyplot as plt
import numpy as np

x  = [1,2,3,5,6]
a = np.sin(x)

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

categories = ["Math", "Physics", "Chem", "CS", "English"]
marks = [78, 85, 62, 92, 74]

fig,ax = plt.subplots(1,2,figsize=(11,4.5))

ax[0].plot(x,a,color='#2ea44f',linewidth=2)
ax[0].set_title('line Chart - sin(x)',color='#2ea44f',fontweight ='bold')
ax[0].set_xlabel("x")
ax[0].set_ylabel("sin(x)")
ax[0].grid(alpha=0.5)

ax[1].bar(categories,marks,color=["#2ea44f", "#38bdf8", "#facc15", "#a78bfa", "#f87171"],edgecolor='black')
ax[1].set_title("Bar Chart — Subject Marks", color="#2ea44f", fontweight="bold")
ax[1].set_xlabel("Subject")
ax[1].set_ylabel("Marks")

 
fig.suptitle("Q1 — 1x2 Subplots: Line Chart & Bar Chart", color="#e5e7eb", fontweight="bold")
plt.tight_layout()

plt.savefig("Day5/Output/Day5_q1.png", dpi=190, bbox_inches="tight")
plt.show()
