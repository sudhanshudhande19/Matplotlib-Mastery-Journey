# 🇬🇧 Create a histogram showing the distribution of heights of 200 people (real-world biometric-style data).

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
number  = np.random.normal(loc=70,scale=10,size=200)

plt.hist(number, bins=10,edgecolor ='pink',label='Age')
plt.title('distribution of heights of 200 people')
plt.xlabel('Age Group')
plt.ylabel('Number Of Age ')
plt.legend()
plt.grid(True,alpha=1)
plt.savefig("Day3/Output/Day3_q13.png", dpi=190, bbox_inches="tight")
plt.show()
