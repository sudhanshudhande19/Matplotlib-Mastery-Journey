# Create a line plot showing a key trend over time (e.g., sales over months, temperature over days).

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('Student_marks_data.csv')
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})

x = np.arange(len(df['Name']))
plt.plot(df['Name'],df['Percentage'],color ='skyblue',label ='Percentagep line',marker ='o')
plt.title('Student Percentage')
plt.xlabel('Student Name')
plt.ylabel('Percentage')
plt.grid(True,alpha=0.5,color='green')
plt.legend()
plt.xticks(x,df['Name'],rotation =90)

plt.tight_layout()
plt.savefig("Day9/Output/Day9_q2.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q1 done")
