# 🇬🇧 Create a histogram with a custom color and edge color (edgecolor='black') for better bar separation.

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
number  = np.random.normal(loc=70,scale=10,size=100)

plt.hist(number,bins=10,color='pink',edgecolor ='black',width =5)
plt.xlabel('Marks')
plt.ylabel('Total  Marks Of Student ')
plt.grid(True,alpha = 1)
plt.savefig("Day3/Output/Day3_q15.png", dpi=190, bbox_inches="tight")
plt.show()