# Create a scatter plot with a color gradient (cmap) based on a numeric value (e.g., temperature or score).

import matplotlib.pyplot as plt
import numpy as np


study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9]
exam_scores = [40, 45, 50, 55, 60, 65, 75, 85, 90]

x= np.array(exam_scores)
exam =np.array(exam_scores)
plt.scatter(study_hours, exam_scores,c=exam,s=x,cmap='viridis')
plt.title('Temperature of 9 Day')
plt.xlabel('Day')
plt.ylabel('Temperature')
plt.grid(True)
plt.savefig("Day4/Output/Day4_q5.png", dpi=190, bbox_inches="tight")
plt.show()