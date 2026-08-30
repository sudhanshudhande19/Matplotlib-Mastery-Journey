# 🇬🇧 Create a horizontal bar chart (plt.barh()) showing the population of 5 different countries.

import matplotlib.pyplot as plt

countries = ['India IN', 'US ','UK','Caneda','China']

population = [1476625576 ,349035494,169931528 ,40467728, 1127227096]

plt.barh(countries,population, color=  'skyblue')
plt.xlabel('Countries Name ')
plt.ylabel('Population')
plt.title('Check of 5 Countries Population')

plt.savefig("Day3/Output/Day3_q2.png", dpi=190, bbox_inches="tight")
plt.show()