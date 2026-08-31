# Create a pie chart showing vote share of 5 political parties in a mock election — real-world-style data.

import matplotlib.pyplot as plt

parties = ['BJP','CJP','INC','BSP','AAP']
vote = [100000,200000,55000,67000,42000]

plt.pie(vote, labels=parties,autopct='%1.1f%%',wedgeprops={'edgecolor' :'black','linewidth' :1,'linestyle' :'-.'})
plt.title('vote share of 5 political parties')
plt.savefig("Day4/Output/Day4_q19.png", dpi=190, bbox_inches="tight")
plt.show()