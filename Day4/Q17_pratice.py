# Create a pie chart showing time spent on different daily activities (sleep, work, study, leisure) — real-world personal time-tracking data.

import matplotlib.pyplot as plt

monthly = ['sleep','work','study','leisure']
budget = [3,2,1.5,2]
color =['skyblue','red','pink','green']

plt.pie(budget, labels=monthly,colors=color,autopct='%1.1f%%',wedgeprops={'edgecolor' :'black','linewidth' :2,'linestyle' :'-.'},shadow=True,startangle=140)
plt.title('Daily  time-tracking activities ')
plt.savefig("Day4/Output/Day4_q17.png", dpi=190, bbox_inches="tight")
plt.show()