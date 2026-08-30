# 🇬🇧 Plot a bar chart comparing the sales of 4 products (A, B, C, D) in a store — real-world retail data.

import matplotlib.pyplot as plt

store = ['Laptop ','Smartphone ','Headphones ','Backpack ']
sales = [75000,25000,1000,900]

plt.bar(store, sales, color ='red')
plt.xlabel('Product Name')
plt.ylabel('Product Sales')
plt.title('comparing the sales of 4 products')
plt.legend()
plt.savefig("Day3/Output/Day3_q3.png", dpi=190, bbox_inches="tight")

plt.show()
