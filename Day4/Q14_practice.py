# Plot a pie chart showing your monthly budget breakdown (rent, food, savings, entertainment) — real-world personal finance data.
import matplotlib.pyplot as plt

monthly = ['rent','food','savings','entertainment']
budget = [10000,1200,3000,4000]

plt.pie(budget, labels=monthly,autopct='%1.1f%%')
plt.title('Monthly Budget ')
plt.savefig("Day4/Output/Day4_q14.png", dpi=190, bbox_inches="tight")
plt.show()