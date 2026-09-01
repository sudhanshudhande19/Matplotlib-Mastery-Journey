# 🇬🇧 Add a colorbar (plt.colorbar()) next to a scatter plot to explain what the color gradient represents.

import matplotlib.pyplot as plt
import numpy as np
advertising_spend = [
5, 7, 9, 11, 13,
15, 17, 19, 21, 23,
25, 27, 29, 31, 33,
35, 37, 39, 41, 43,
45, 47, 49, 51, 53,
55, 57, 59, 61, 63,
65, 67, 69, 71, 73,
75, 77, 79, 81, 83,
85, 87, 89, 91, 93,
95, 97, 99, 101, 103
]

sales_revenue = [
50, 55, 60, 65, 70,
75, 80, 85, 90, 95,
100, 105, 110, 115, 120,
125, 130, 135, 140, 145,
150, 155, 160, 165, 170,
175, 180, 185, 190, 195,
200, 205, 210, 215, 220,
225, 230, 235, 240, 245,
250, 255, 260, 265, 270,
275, 280, 285, 290, 295
]

x = np.array(sales_revenue)
plt.scatter(advertising_spend,sales_revenue,c=x,cmap='cividis')
plt.colorbar()
plt.title('Advertising spend Revenue')
plt.xlabel('Advertising spend')
plt.ylabel('sales Revenue')
plt.grid(True)
plt.savefig("Day4/Output/Day4_q8.png", dpi=190, bbox_inches="tight")
plt.show()