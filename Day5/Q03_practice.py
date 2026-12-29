# Use figsize to create a large figure (e.g., 12x8 inches) and compare it visually with a small figure (e.g., 4x3 inches).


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


x = np.linspace(0, 10, 100)
y = np.sin(x)
 

fig1,ax1 =plt.subplots(figsize=(12,8))
ax1.plot(x,y,color='yellow',label='Sin(X)',linewidth=2)
ax1.set_title("Large Figure — figsize=(12, 8)",fontweight='bold')
ax1.set_xlabel('x')
ax1.set_ylabel('sin(x)')
ax1.grid(True)
ax1.legend()

plt.savefig("Day5/Output/Day5_q3_1.png", dpi=190, bbox_inches="tight")

fig2,ax2 = plt.subplots(figsize=(4,3))
ax2.plot(x,y,color='green',label='sin(x)',linewidth=2)
ax2.set_title("Large Figure — figsize=(4,3)",fontweight='bold')
ax2.set_xlabel('x')
ax2.set_ylabel('sin(x)')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.savefig("Day5/Output/Day5_q3_2.png", dpi=190, bbox_inches="tight")
plt.show()