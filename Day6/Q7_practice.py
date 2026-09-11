# Rotate x-axis tick labels (rotation=45) on a bar chart with long category names to prevent overlap.

import matplotlib.pyplot as plt
import numpy as np

store = ['Laptop ','Smartphone ','Headphones ','Backpack ']
sales_weel1 = [75000,25000,1000,900]
sales_weel2 = [100000,50000,15000,1500]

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


x = np.arange(len(store))
width = 0.5
plt.bar(x - width, sales_weel1, color ='blue', label = '1 Week Sales')
plt.bar(x, sales_weel2, color ='red', label = '2 Week Sales')
plt.xlabel('Product Name')
plt.ylabel('Product Sales')
plt.title('comparing the sales of 4 products')
plt.xticks(x,store,rotation=45)
plt.legend()

plt.savefig("Day6/Output/Day6_q7.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q7 done")
