# Plot a scatter chart where marker size represents a third variable (e.g., city population size on a map-like scatter).


import matplotlib.pyplot as plt
import numpy as np


study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9]
exam_scores = [40, 45, 50, 55, 60, 65, 75, 85, 90]

x= np.array(exam_scores)
plt.scatter(study_hours, exam_scores,s=x)
plt.title('Study Hours vs Exam Score')
plt.xlabel('Study Hours')
plt.ylabel('Exam Score')
plt.grid(True)
plt.savefig("Day4/Output/Day4_q4.png", dpi=190, bbox_inches="tight")
plt.show()