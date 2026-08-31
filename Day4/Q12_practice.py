# Plot a pie chart with percentage labels using autopct='%1.1f%%'.

import matplotlib.pyplot as plt

subj = ['IPhone','Samsung','IM','VIVO']
marks = [80,90,60,55]

plt.pie(marks, labels=subj, autopct='%1.1f%%')
plt.title('share of 4 mobile brands.')
plt.savefig("Day4/Output/Day4_q12.png", dpi=190, bbox_inches="tight")
plt.show()