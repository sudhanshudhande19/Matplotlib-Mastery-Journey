import matplotlib.pyplot as plt

year = [2000,2005,2010,2015,2010,2025,2030]
sudhanshu_salary = [20000,50000,65000,40000,80000,100000,63000]
Rahul_salary =[30000,50000,40000,80000,65400,70000,82200]
Kunal_salary =[80000,50000,65300,74600,92000,43520,83240]
Ayush_salary =[20000,42000,65420,86320,43210,50000,80000]

plt.plot(year,sudhanshu_salary, color = 'red',   linewidth = 4 ,linestyle  = '-')
plt.plot(year,Rahul_salary,     color = 'blue',  linewidth = 4 ,linestyle  = '--')
plt.plot(year,Kunal_salary,     color = 'green', linewidth = 4 ,linestyle  = ':')
plt.plot(year,Ayush_salary,     color = 'yellow',linewidth = 4 ,linestyle = '-.')

plt.xlabel('Year')
plt.ylabel('Salary')
plt.title("Employee Salary ")

plt.savefig("Day2/Output/Day2_q3.png", dpi=150, bbox_inches="tight")
plt.show()