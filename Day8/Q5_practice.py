# Plot a stack plot showing daily time spent on 4 activities (sleep, work, study, leisure) over a week.

import matplotlib.pyplot as plt

day = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
sleep = [8,7,8,7,6,9,10]
work =[8,9,8,9,10,6,4]
study =[4,5,3,4,4,5,3]
leisure =[4,3,5,4,4,4,7]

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

color = ['skyblue','orange','green','red']
label =['Sleep','work','Study','Leisure']

plt.figure(figsize=(10,6))

plt.stackplot(day,sleep,work,study,leisure,
              colors=color,
              labels=label)
plt.title('Daily Time Spent On 4 Activities')
plt.xlabel('Day')
plt.ylabel('Hours')
plt.legend(loc='upper right')
plt.tight_layout()

plt.savefig("Day8/Output/Day8_q5.png", dpi=190, bbox_inches="tight")
plt.close()

print("Saved Day8_q5.png")