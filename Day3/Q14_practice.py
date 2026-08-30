#  🇬🇧 Plot a histogram of ages of customers visiting a shop in a day — real-world business data.

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
number  = np.random.normal(loc=40,scale=10,size=40)


plt.hist(number, bins=5,edgecolor ='pink',label='Age')
plt.title('Customers visiting a shop ')
plt.xlabel('Age Group')
plt.ylabel('Number Of Age ')
plt.legend()
plt.grid(True,alpha=1)
plt.savefig("Day3/Output/Day3_q14.png", dpi=190, bbox_inches="tight")
plt.show()

