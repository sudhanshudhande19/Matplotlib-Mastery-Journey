# Create a pie chart with custom colors for each slice.

import matplotlib.pyplot as plt

monthly = ['rent','food','savings','entertainment']
budget = [10000,1200,3000,4000]
color =['skyblue','red','pink','green']

plt.pie(budget, labels=monthly,colors=color,autopct='%1.1f%%')
plt.title('Monthly Budget ')
plt.savefig("Day4/Output/Day4_q15.png", dpi=190, bbox_inches="tight")
plt.show()