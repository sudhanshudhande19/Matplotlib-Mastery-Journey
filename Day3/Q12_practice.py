# 🇬🇧 Plot a histogram with a custom number of bins (bins=10) and observe how the shape changes with bins=30.

import matplotlib.pyplot as plt
import numpy as np
 
ages = [
    34, 28, 36, 45, 27, 27, 45, 37, 25, 35,
    25, 25, 32, 10, 12, 24, 19, 33, 20, 15,
    44, 27, 30, 15, 24, 31, 18, 33, 23, 27,
    23, 48, 29, 19, 38, 17, 32, 10, 16, 31,
    37, 31, 28, 26, 15, 22, 25, 40, 33, 12,
    33, 26, 23, 36, 40, 39, 21, 26, 33, 39,
    25, 28, 18, 18, 38, 43, 29, 40, 33, 23,
    33, 45, 29, 45, 3, 38, 30, 27, 30, 10,
    27, 33, 44, 24, 21, 24, 39, 33, 24, 35,
    30, 39, 22, 26, 26, 15, 32, 32, 30, 27
]
 
plt.hist(ages,bins=10,edgecolor ='skyblue',label='Age',linestyle ='-.')
plt.title('Age Distribution of YouTube Viewer')
plt.xlabel('Age Group')
plt.ylabel('Number Of Viewers')
plt.grid(True,alpha =1)
plt.legend()
plt.savefig("Day3/Output/Day3_q12_1.png", dpi=190, bbox_inches="tight")
plt.show()
print('-------------------------------')
 
plt.hist(ages,bins=30,edgecolor ='skyblue',label='Age',linestyle ='-.')
plt.title('Age Distribution of YouTube Viewer')
plt.xlabel('Age Group')
plt.ylabel('Number Of Viewers')
plt.grid(True,alpha =1)
plt.legend()
plt.savefig("Day3/Output/Day3_q12_2.png", dpi=190, bbox_inches="tight")
plt.show()
