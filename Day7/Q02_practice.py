# Set title, xlabel, and ylabel using the OO methods ax.set_title(), ax.set_xlabel(), ax.set_ylabel() instead of plt.title() etc.

import matplotlib.pyplot as plt

male_student_name = ['sudhanshu','Kunal','Aditya','Rahul','Hitesh','Ayush','Omkar','Kulbhushan']
marks =[90,75,83,61,73,60,45,80]

female_student_name = ['Kavita','Prachi','Payal','Surbhi','Mona','Madhuri','Ishika','Achal']
marks_female = [80,70,75,61,84,73,93,61]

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


fig,ax = plt.subplots(1,2,figsize=(10,4))
ax[0].plot(male_student_name,marks,marker ='o',color='skyblue')
ax[0].set_title('Male Student Marks')
ax[0].set_xlabel('Name')
ax[0].set_ylabel('Marks')
ax[0].grid(True,alpha=1,color='green')
plt.setp(ax[0].get_xticklabels(), rotation=45, ha='right')

ax[1].plot(female_student_name,marks_female,color='red',marker ='^')
ax[1].set_title('Female Student Marks')
ax[1].set_xlabel('Name')
ax[1].set_ylabel('Marks')
ax[1].grid(True,color='green',alpha=1)
plt.setp(ax[1].get_xticklabels(), rotation=45, ha='right')

plt.savefig("Day7/Output/Day7_q2.png", dpi=190, bbox_inches="tight")
print("Saved Day7_q2.pn")
plt.show