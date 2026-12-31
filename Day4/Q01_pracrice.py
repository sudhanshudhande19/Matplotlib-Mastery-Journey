# Create a scatter plot showing the relationship between study hours and exam marks for 30 students.

import matplotlib.pyplot as plt
import numpy as np
students =[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
students_hours=[2,3,4,5,69,6,3,7,4,15,3,1,2,9,7,4,2,6,4,5,8,9,3,4,7,1,3,6,8,5]
students_exam_marks = [55,22,33,44,82,95,71,60,80,90,70,34,82,64,91,97,64,81,37,59,29,65,97,89,69,38,48,55,76,46]

x = np.array(students_exam_marks)

plt.scatter(students,students_hours, label ='Study Hours',color ='red')
plt.scatter(students,students_exam_marks,label='Exam Marks',c=x,cmap='viridis')
plt.colorbar(label='score')
plt.title('30 Student (Study Hours and Exam Marks)')
plt.xlabel('30 Student')
plt.ylabel('Hours and Marks')
plt.legend()
plt.grid(True)
plt.savefig("Day4/Output/Day4_q1.png", dpi=190, bbox_inches="tight")
plt.show()