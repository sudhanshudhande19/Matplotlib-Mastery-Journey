# Create a real-world stock price chart and annotate the highest and lowest points with labels.

import matplotlib.pyplot as plt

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

days = ['Mon','Tue','wed','Thu','Fri','Sat','Sun']

stock_price =[120,125,122,120,128,135,140]

plt.plot(days,stock_price,marker='o',label ='Price Line')
plt.annotate('height Price',xy =('Sun',140))
plt.annotate('lowest Price',xy =('Mon',120))

plt.text('Sun',140,'Height Price')
plt.text('Mon',120,'lowest Price')
plt.title('Stock Price chart')
plt.xlabel('Day')
plt.ylabel('Stock')
plt.legend()
plt.grid(True)
plt.savefig("Day6/Output/Day6_q6.png", dpi=190, bbox_inches="tight")
plt.close()
print("Q6 done")
