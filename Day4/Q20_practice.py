# Plot your own real-life pie chart — e.g., how you spent your last 24 hours (sleep, screen time, study, other activities)

import matplotlib.pyplot as plt

spent = ['sleep','screen time','study','play','other activities']
time = [8,5,6,2,2]

plt.pie(time, labels=spent,autopct='%1.1f%%',wedgeprops={'edgecolor' :'black','linewidth' :1,'linestyle' :'--'})
plt.title('spent your last 24 hours')
plt.savefig("Day4/Output/Day4_q11.png", dpi=190, bbox_inches="tight")
plt.show()