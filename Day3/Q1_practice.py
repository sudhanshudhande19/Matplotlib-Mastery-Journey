# 🇬🇧 Create a vertical bar chart showing marks of 5 subjects (Math, Physics, Chem, CS, English) for one student.

import matplotlib.pyplot as plt

sub = ['Math', 'Physics', 'Chem', 'CS', 'English']
marks =[85,78,92,88,74]

plt.bar(sub, marks, color ='red')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.title('5 Subject Marks')

plt.savefig("Day3/Output/Day3_q1.png", dpi=150, bbox_inches="tight")
plt.show()
