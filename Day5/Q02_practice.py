# Create a 2x2 grid of subplots showing 4 different chart types (line, bar, scatter, histogram) together in one figure.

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

sub = ['java','c','c++','python','php']
line_chart = [75,90,60,95,58]
plt.subplots(2,2,figsize=(10,4))
plt.subplot(2,2,1)
plt.plot(sub,line_chart,linestyle='-.',color='red',linewidth=2,label='A')
plt.title('subject marks')
plt.xlabel('Subject')
plt.ylabel('marks')
plt.legend()
plt.grid(True)

plt.subplot(2,2,2)
plt.bar(sub,line_chart,color=['red','pink','blue','green','orange'],edgecolor='black')
plt.title('Suject Marks')
plt.xlabel('Subject Name')
plt.ylabel('Marks')
plt.grid(True,alpha=0.5)

plt.subplot(2,2,3)
plt.scatter(sub,line_chart,color='red')
plt.title('Subject Marks')
plt.xlabel('Subject Marks')
plt.ylabel('Marks')
plt.grid(True)
plt.tight_layout()

plt.subplot(2,2,4)

np.random.seed(42)
number  = np.random.normal(loc=70,scale=10,size=100)

plt.hist(number,bins=10,edgecolor ='red',width =5)
plt.xlabel('Marks')
plt.ylabel('Total  Marks Of Student ')
plt.grid(True,alpha = 1)

plt.savefig("Day5/Output/Day5_q2.png", dpi=190, bbox_inches="tight")
plt.show()