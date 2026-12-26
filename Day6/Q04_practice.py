# Customize x-axis and y-axis tick labels (plt.xticks(), plt.yticks()) — e.g., show month names instead of numbers.

import matplotlib.pyplot as plt
import numpy as np

month =['Jan','Fed','Mar','Arp','May','Jun']
temperature =[22,25,29,34,31,27]
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 10,
})

plt.plot(month,temperature,color ='green',label ='Temperature line')
plt.title('Month Temperature')
plt.xlabel('Month')
plt.ylabel('Temperature')
plt.xticks(month)
plt.yticks([20,55,30,44,22,50])
plt.legend()
plt.grid(True)
plt.savefig("Day6/Output/Day6_q4.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q4 done")
