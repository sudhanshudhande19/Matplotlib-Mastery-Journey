# Create your own real-life 2x2 dashboard — e.g., your weekly study hours (bar), daily screen time trend (line), subject-wise time distribution (pie), and sleep hours distribution (histogram).

import matplotlib.pyplot as plt
import numpy as np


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

GREEN, BLUE, YELLOW, PURPLE, RED = "#2ea44f", "#38bdf8", "#facc15", "#a78bfa", "#f87171"

week = np.arange(1,8)
week_hours = [1.5,2,5,2,9,7,10]

screen_time = [6,4,7.5,9,8,10,6]

sleep_hour =[8,10,9,11,6,12,7]
subj = ['Java','Math','Python','C++','SQL','PHP','DBMS']

fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 4, 1)
ax2 = fig.add_subplot(1, 4, 2)
ax3 = fig.add_subplot(1, 4, 3)
ax4 = fig.add_subplot(1, 4, 4)

ax1.bar(week,week_hours,label ='Study Time',color=["green", "skyblue", "yellow", "purple", "red",'pink','orange'],edgecolor='black')
ax1.set_xlabel('Week Day')
ax1.set_ylabel('Hours')
ax1.set_title('weekly study hours')
ax1.legend()
ax1.grid(True)


ax2.plot(week,screen_time,label ='Screen Time',color= "green")
ax2.set_xlabel('Week Day')
ax2.set_ylabel('Screen time')
ax2.set_title('daily screen time')
ax2.legend()
ax2.grid(True)

ax3.pie(week_hours,labels=subj,colors=["green", "skyblue", "yellow", "purple", "red",'pink','orange'],autopct='%1.f%%',shadow=True)
ax3.set_title('subject-wise time distribution')
ax3.grid(True)


ax4.hist(sleep_hour,bins=5,color='pink',edgecolor='black')
ax4.set_xlabel('Week Day')
ax4.set_ylabel('Sleep Hour')
ax4.set_title('sleep hours distribution')
ax4.legend()

fig.suptitle("Week plan", color="#e5e7eb", fontsize=14, fontweight="bold")
plt.savefig("Day5/Output/Day5_q10.png", dpi=190, bbox_inches="tight")
plt.show()