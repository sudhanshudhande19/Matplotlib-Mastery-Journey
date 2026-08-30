# 🇬🇧 Create a bar chart with custom colors for each bar (use a different color for each category).

import matplotlib.pyplot as plt
import numpy as np

store = ['Laptop ','Smartphone ','Headphones ','Backpack ']
sales_weel1 = [75000,25000,1000,900]
sales_weel2 = [100000,50000,15000,1500]

x = np.arange(len(store))
width = 0.5
plt.bar(x - width, sales_weel1, color ='black', label = '1 Week Sales')
plt.bar(x, sales_weel2, color ='red', label = '2 Week Sales')
plt.xlabel('Product Name')
plt.ylabel('Product Sales')
plt.title('comparing the sales of 4 products')
plt.xticks(x,store)
plt.legend()
plt.savefig("Day3/Output/Day3_q4.png", dpi=190, bbox_inches="tight")
plt.show()
