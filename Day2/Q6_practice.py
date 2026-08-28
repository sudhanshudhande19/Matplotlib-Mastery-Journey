import matplotlib.pyplot as plt
import numpy as np
year = [2000,2005,2010,2015,2010,2025,2030]
sudhanshu_salary = [20000,50000,65000,40000,80000,100000,63000]

Ayush_salary =[20000,42000,65420,86320,43210,50000,80000]

plt.plot(year,sudhanshu_salary, color = 'red',   linewidth = 4 ,linestyle  = '-',marker ='o')
plt.plot(year,Ayush_salary,     color = 'yellow',linewidth = 4 ,linestyle = '-.',marker ='s')

plt.xlabel('Year')
plt.ylabel('Salary')
plt.title("Employee Salary ")
plt.legend(loc ='upper right')
plt.savefig("Day2/Output/Day2_q6.1.png", dpi=150, bbox_inches="tight")
plt.show()

plt.legend(loc='lower left')
plt.savefig("Day2/Output/Day2_q6.2.png", dpi=150, bbox_inches="tight")
plt.show()

plt.legend(loc='best')
plt.savefig("Day2/Output/Day2_q6.3.png", dpi=150, bbox_inches="tight")
plt.show()