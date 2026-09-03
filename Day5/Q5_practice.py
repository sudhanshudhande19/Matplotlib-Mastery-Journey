# Create a real-world dashboard: plot a company's monthly revenue (line), expenses by category (bar), and profit margin distribution (histogram) in a single 1x3 subplot figure.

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


month = [1,2,3,4,5,6,7,8,9,10,11,12]
revenue = [5000,15000,28000,25000,50000,75000,85000,98000,100000,91000,120000,150000]

fig,ax1 = plt.subplots(1,3,figsize=(11,4.5))

ax1[0].plot(month,revenue,linewidth = 2,color='green',label="revenue")
ax1[0].set_title('Company Montyly Revenue')
ax1[0].set_xlabel('Moth')
ax1[0].set_ylabel('Mothly Revenue')
ax1[0].grid(True)
plt.legend()
plt.tight_layout()

ax1[1].bar(month,revenue,linewidth = 2,color='green',label="revenue")
ax1[1].set_title('Company Montyly Revenue')
ax1[1].set_xlabel('Moth')
ax1[1].set_ylabel('Mothly Revenue')
ax1[1].grid(True)
plt.legend()
plt.tight_layout()

ages = [
    34, 28, 36, 45, 27, 27, 45, 37, 25, 35,
    25, 25, 32, 10, 12, 24, 19, 33, 20, 15,
    44, 27, 30, 15, 24, 31, 18, 33, 23, 27,
    23, 48, 29, 19, 38, 17, 32, 10, 16, 31,
    37, 31, 28, 26, 15, 22, 25, 40, 33, 12,
    33, 26, 23, 36, 40, 39, 21, 26, 33, 39,
    25, 28, 18, 18, 38, 43, 29, 40, 33, 23,
    33, 45, 29, 45, 3, 38, 30, 27, 30, 10,
    27, 33, 44, 24, 21, 24, 39, 33, 24, 35,
    30, 39, 22, 26, 26, 15, 32, 32, 30, 27
]
 
plt.hist(ages,bins=10,edgecolor ='skyblue',label='Age',linestyle ='-.')
ax1[2].set_title('Age Distribution of YouTube Viewer')
ax1[2].set_xlabel('Age Group')
ax1[2].set_ylabel('Number Of Viewers')
ax1[2].grid(True,alpha =1)
plt.legend()
plt.tight_layout()
plt.savefig("Day5/Output/Day5_q5.png", dpi=190, bbox_inches="tight")
plt.show()