# Create a line plot and add an annotation (plt.annotate()) pointing to the highest value with an arrow.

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
x = [1,2,3,4,5]
y =[10,20,34,25,15]

                                                                         
plt.plot(x,y,marker='o')

plt.annotate("highest Point",xy =(3,34),xytext =(4,40),arrowprops=dict(arrowstyle='->'))
plt.title('5 Subject Marks')
plt.xlabel('Subject No')
plt.ylabel('Marks')
plt.legend()
plt.grid(True)
plt.savefig("Day6/Output/Day6_q1.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q1 done")
