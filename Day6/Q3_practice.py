# Add gridlines to a plot using plt.grid() and compare with/without gridlines versions.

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
plt.grid(True)
plt.savefig("Day6/Output/Day6_q3_1.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q3.1 done")


#-------------------------------------------------------------------
#   without gridlines versions.

plt.plot(players,runs,color ='red',marker ='o',label='runs')
plt.text('sudhanshu',1800,'Record High')
plt.title('Runs Scored By Players')
plt.xlabel('Player name')
plt.ylabel('Runs')
plt.legend()
plt.savefig("Day6/Output/Day6_q3_2.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q3.2 done")
