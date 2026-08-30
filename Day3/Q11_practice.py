# 🇬🇧 Create a histogram of 100 randomly generated exam scores (using NumPy's random.normal).

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
number  = np.random.normal(loc=70,scale=10,size=100)

plt.hist(number,bins=10,edgecolor ='red',width =5)
plt.xlabel('Marks')
plt.ylabel('Total  Marks Of Student ')
plt.grid(True,alpha = 1)
plt.savefig("Day3/Output/Day3_q11.png", dpi=190, bbox_inches="tight")
plt.show()