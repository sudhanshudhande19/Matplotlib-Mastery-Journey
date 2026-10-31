import matplotlib.pyplot as plt

year = [2000,2005,2010,2015,2010,2025,2030]
employee_salary = [20000,50000,65000,40000,80000,100000,63000]

#plt.plot(year,employee_salary,color = 'red')
plt.plot(year,employee_salary,color ='#FF5733')

plt.xlabel('Year')
plt.ylabel('Salary')
plt.title("Employee Salary ")

plt.savefig("Day2/Output/Day2_q1.png", dpi=150, bbox_inches="tight")
plt.show()

