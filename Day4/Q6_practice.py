# Plot two different groups (e.g., Class A vs Class B students) on the same scatter chart with different colors and a legend

import matplotlib.pyplot as plt
import numpy as np

class_a_hours = [2, 4, 6, 8]
class_a_scores = [45, 55, 65, 85]
 
class_b_hours = [1, 3, 5, 7, 9]
class_b_scores = [40, 50, 60, 70, 90]

plt.scatter(class_a_hours,class_a_scores,c='red',label ='Class A')
plt.scatter(class_b_hours,class_b_scores,c='blue',label='Class B')

plt.title('Class A vs Class B')
plt.legend()
plt.grid(True)
plt.savefig("Day4/Output/Day4_q6.png", dpi=190, bbox_inches="tight")
plt.show()