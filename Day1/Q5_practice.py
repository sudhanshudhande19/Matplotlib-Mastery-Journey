import matplotlib.pyplot as plt

years = ['Maths', 'Python', 'Java', 'SQL', 'C++']
x_sachin = [50,90,60,70,65]

plt.plot(years,x_sachin, color = 'green',linestyle = '-.',label = 'Student Marks')

plt.title("Student Marks Across Subjects")
plt.xlabel("Subject ")
plt.ylabel("SuMarksbject")
plt.grid(alpha = 0.3)
plt.legend()
# save the output in output Folder name
plt.savefig("Day1/Output/Day1_q5.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q5 done")