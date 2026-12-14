# Add either a scatter plot (relationship between two variables) or a pie chart (proportional breakdown), whichever fits your data best.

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
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})

marks = [np.mean(df['Maths']),np.mean(df['Physics']),np.mean(df['Chemistry']),np.mean(df['English']),np.mean(df['CS'])]

plt.pie(
    marks,
    labels=sub,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Average Marks Distribution")
plt.tight_layout()
plt.savefig("Day9/Output/Day9_q5.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q5 done")
