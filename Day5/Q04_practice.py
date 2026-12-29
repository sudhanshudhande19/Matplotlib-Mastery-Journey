# Create subplots and use plt.tight_layout() to fix overlapping titles/labels — show the "before" and "after" difference.

import matplotlib.pyplot as plt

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


x = [1, 2, 3, 4, 5]
y1 = [i * 2 for i in x]
y2 = [i ** 2 for i in x]


plt.subplot(1, 2, 1) 
plt.plot(x, y1,label ='x',color='red')
plt.title('Double of x')
plt.legend()
plt.subplot(1, 2, 2)
plt.plot(x, y2,label='X',color='orange')
plt.title('Square of x')
plt.legend()
plt.tight_layout()
plt.savefig("Day5/Output/Day5_q4.png", dpi=190, bbox_inches="tight")
plt.show()