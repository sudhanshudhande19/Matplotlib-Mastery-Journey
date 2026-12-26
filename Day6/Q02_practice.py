# Use plt.text() to add a free-floating text label anywhere on a chart (e.g., "Record High" near a peak).
 

import matplotlib.pyplot as plt


players =['sudhanshu','Kuna','Aditya']
runs = [1800,1200,1500]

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
plt.plot(players,runs,color ='red',marker ='o',label='runs')

plt.text('sudhanshu',1800,'Record High')
plt.title('Runs Scored By Players')
plt.xlabel('Player name')
plt.ylabel('Runs')
plt.legend()
plt.savefig("Day6/Output/Day6_q2.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q2 done")
