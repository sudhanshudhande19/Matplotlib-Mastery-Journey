# Create a scatter plot with custom marker color and size (c and s parameters).

import matplotlib.pyplot as plt
import numpy as np


study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9]
exam_scores = [40, 45, 50, 55, 60, 65, 75, 85, 90]


plt.scatter(study_hours, exam_scores,c='red',s=20)
plt.title('Study Hours vs Exam Score')
plt.xlabel('Study Hours')
plt.ylabel('Exam Score')
plt.grid(True)
plt.savefig("Day4/Output/Day4_q3.png", dpi=190, bbox_inches="tight")
plt.show()