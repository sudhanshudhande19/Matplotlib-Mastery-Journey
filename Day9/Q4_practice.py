# Create a histogram showing the distribution of a key numeric variable in your dataset.

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('Student_marks_data.csv')
sub = ['Maths','Physics','Chemistry','English','CS']
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#969ba3",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})

plt.hist(df['English'],bins=10,edgecolor='pink',label='Maths')
plt.title('Distribution English Marks')
plt.xlabel('English Subject')
plt.ylabel('Frequency')
plt.grid(True,alpha=0.5,color='green')
plt.tight_layout()
plt.savefig("Day9/Output/Day9_q4.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q4 done")
