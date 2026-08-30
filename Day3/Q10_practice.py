# 🇬🇧 Plot a bar chart comparing daily study hours for a week (Mon–Sun) — your own real-life data.

import matplotlib.pyplot as plt

week = ['Mon','Tue','Wed','Thus','Frid','Sat','Sun']
daily_hours = [5,4,4.30,3,6,8,12]

plt.bar(week, daily_hours,color ='skyblue',label ='Daily Hours')
plt.title('comparing daily study hours for a week')
plt.xlabel('week')
plt.ylabel('Hours')
plt.legend()
plt.savefig("Day3/Output/Day3_q10.png", dpi=190, bbox_inches="tight")
plt.show()