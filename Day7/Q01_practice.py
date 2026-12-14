# Recreate a simple line plot using the OO approach: fig, ax = plt.subplots() then ax.plot(), instead of plt.plot()

import matplotlib.pyplot as plt
x = [2,3,4,5,6,7,8,9,10]
y1 = [i * 2 for i in x]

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

fig, ax = plt.subplots(1,1)
ax.plot(x,y1,color ='red',marker='o')
ax.set_title('Square of x')
ax.grid(True,alpha=0.5,color ='yellow')

plt.savefig("Day7/Output/Day7_q1.png", dpi=190, bbox_inches="tight")
print("Saved Day7_q1.pn")
plt.show()