# 🇬🇧 Plot a grouped bar chart comparing 2 students' marks across 5 subjects (bars placed side by side per subject).

import matplotlib.pyplot as plt
import numpy as np

sub = ['Java','Python','SQL','Math','DSA']
student1 = [85,96,65,66,50]
students2 = [90,60,75,55,66]

x = np.arange(len(sub))
width = 0.5

plt.bar(x - width, student1, color ='pink', width=width, label = "Kunal")
plt.bar(x, students2, color = 'green', width=width, label ='Ayush')

plt.title('comparing 2 students marks')
plt.xlabel('5 Subject')
plt.ylabel(' Subject Marks')
plt.xticks(x,sub)
plt.legend()
plt.tight_layout()
plt.savefig("Day3/Output/Day3_q5.png", dpi=190, bbox_inches="tight")
plt.show()