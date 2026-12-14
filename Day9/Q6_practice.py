# Arrange all the above charts into a single 2x2 (or similar) subplot dashboard using plt.subplots().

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
    "xtick.color": "#969ba3",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})

fig,ax = plt.subplots(2,2,figsize=(16,10))
ax[0][0].plot(df['Name'],df['Percentage'],color ='red',marker='o',linestyle='-.')
ax[0][0].set_title('Student Percentage')
ax[0][0].set_xlabel('Student Name')
ax[0][0].set_ylabel('Percentage')
ax[0][0].grid(True,color='green',alpha=0.5)
plt.setp(ax[0][0].get_xticklabels(), rotation=95, ha='right')

sub = ['Maths','Physics','Chemistry','English','CS']
mark = [df['Maths'].mean(),df['Physics'].mean(),df['Chemistry'].mean(),df['English'].mean(),df['CS'].mean()]
ax[0][1].bar(sub,mark,label ='Marks',edgecolor ='black',)
ax[0][1].set_title('Compare Subject And Marks')
ax[0][1].set_xlabel('Subject Name')
ax[0][1].set_ylabel('Subject Marks')
ax[0][1].grid(True,color='green',alpha=0.5)
plt.legend()

ax[1][0].hist(df['English'],bins=10,edgecolor='pink',label='Maths')
ax[1][0].set_title('Distribution English Marks')
ax[1][0].set_xlabel('English Subject')
ax[1][0].set_ylabel('Frequency')
ax[1][0].grid(True,alpha=0.5,color='green')

ax[1][1].pie(mark,labels=sub,autopct='%1.1f%%')
ax[1][1].set_title("Average Marks Distribution")
plt.tight_layout()
plt.savefig("Day9/Output/Day9_q6.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q6 done")
