# Create a plot with a custom grid style (dashed gridlines, specific color, reduced opacity via alpha).

import matplotlib.pyplot as plt

x = ['sub1','sub2','sub3','sub4','sub5']
y = [80,60,90,40,73]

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


plt.plot(x,y,color ='green',label ='Marks',marker='o')
plt.title('5 suject Marks')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.grid(linestyle='--',color='red',alpha=0.5)
plt.legend()
plt.savefig("Day6/Output/Day6_q8.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q8 done")
