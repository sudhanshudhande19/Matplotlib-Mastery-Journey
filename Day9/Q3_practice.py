# Create a bar chart comparing categories within your dataset (e.g., product-wise sales, subject-wise marks).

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

marks = [df['Maths'].mean(),df['Physics'].mean(),df['Chemistry'].mean(),df['English'].mean(),df['CS'].mean()]
plt.bar(sub,marks,color ='skyblue',edgecolor ='black')
plt.title('Compare Subject And Marks')
plt.xlabel('Subject Name')
plt.ylabel('Subject Marks')
plt.grid(True,alpha=0.5,color='green',linestyle='--')
plt.tight_layout()
plt.savefig("Day9/Output/Day9_q3.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q3 done")
