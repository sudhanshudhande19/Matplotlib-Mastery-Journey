import matplotlib.pyplot as plt

years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
x_sachin = [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500]
y_kohli  = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]

plt.plot(x_sachin,years,color = 'green',label = 'sin(x)')
plt.plot(y_kohli, years,color = 'red',label = 'cos(x)')

plt.title("Yearly Runs")
plt.xlabel("Year")
plt.ylabel("Runs")
plt.legend()
# save the output in output Folder name
plt.savefig("Day/Output/Day1_q4.png", dpi=150, bbox_inches="tight")

plt.close()
print("Q4 done")