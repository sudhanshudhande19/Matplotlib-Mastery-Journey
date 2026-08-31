# Create a pie chart with an "exploded" slice highlighting the largest category (explode parameter).

import matplotlib.pyplot as plt

subj = ['IPhone','Samsung','IM','VIVO']
marks = [80,90,60,55]
explod = [0,0.1,0,0]

plt.pie(marks, labels=subj,explode=explod,autopct='%1.1f%%')
plt.title('share of 4 mobile brands.')
plt.savefig("Day4/Output/Day4_q13.png", dpi=190, bbox_inches="tight")
plt.show()