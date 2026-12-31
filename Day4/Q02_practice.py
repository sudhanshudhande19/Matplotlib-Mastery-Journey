# Plot a scatter chart comparing height (cm) vs weight (kg) of 50 people — real-world health data.

import matplotlib.pyplot as plt
import numpy as np

people =[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50]
heights = [
150, 152, 154, 156, 158,
160, 162, 164, 166, 168,
170, 172, 174, 176, 178,
180, 182, 184, 186, 188,
190, 192, 194, 196, 198,
160, 162, 164, 166, 168,
170, 172, 174, 176, 178,
180, 182, 184, 186, 188,
190, 192, 194, 196, 198,
200, 202, 204, 206, 208
]
weights = [
45, 47, 48, 50, 52,
53, 55, 56, 58, 60,
62, 63, 65, 67, 69,
71, 73, 75, 77, 79,
81, 83, 85, 87, 89,
52, 54, 57, 59, 61,
63, 65, 67, 69, 71,
73, 75, 77, 79, 81,
83, 85, 87, 89, 91,
93, 95, 97, 99, 101
]
x= np.array(heights)
y = np.array(weights)
plt.scatter(people,heights,c=x,label='Heights',cmap='viridis')
plt.colorbar(label='Score Heights')
plt.scatter(people,weights,c=y,label='Weights',cmap='plasma')
plt.colorbar(label='Score Weights')
plt.grid(True)
plt.legend()
plt.savefig("Day4/Output/Day4_q2.png", dpi=190, bbox_inches="tight")
plt.show()