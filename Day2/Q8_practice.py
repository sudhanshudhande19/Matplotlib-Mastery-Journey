import matplotlib.pyplot as plt

weeks = ['W1', 'W2', 'W3', 'W4', 'W5', 'W6', 'W7', 'W8']
july_expenses = [1800, 2200, 1500, 2600, 1900, 2100, 1700, 2400]
august_expenses = [2000, 1700, 2500, 1600, 2300, 2600, 1900, 2100]


plt.plot(weeks,july_expenses, color = 'red', linewidth = 4, linestyle ='-.', marker = 'o', label = 'July Month')
plt.plot(weeks,august_expenses, color = 'green', linewidth = 4,linestyle ='--', marker ='s',label ='August Month')

plt.title('Weekly Expenses')
plt.xlabel(' Week ')
plt.ylabel(' Month')

plt.legend()
plt.savefig("Day2/Output/Day2_q8.png", dpi=150, bbox_inches="tight")
plt.show()