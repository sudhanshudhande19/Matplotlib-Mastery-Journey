# Create a basic pie chart showing market share of 4 mobile brands.

import matplotlib.pyplot as plt

subj = ['IPhone','Samsung','IM','VIVO']
marks = [80,90,60,55]

plt.pie(marks, labels=subj)
plt.title('share of 4 mobile brands.')
plt.savefig("Day4/Output/Day4_q11.png", dpi=190, bbox_inches="tight")
plt.show()