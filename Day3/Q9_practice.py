# 🇬🇧 Create a bar chart showing average temperature of your city for each month of the year (real-world weather data).

import matplotlib.pyplot as plt
import numpy as np

month =  ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
January= [22, 24, 23, 25, 21, 20, 22, 24, 26, 25, 23, 22, 24, 26, 27, 25, 24, 23, 22, 24, 26, 27, 25, 24, 23, 22, 24, 25, 26, 27, 25]
February=[24, 25, 26, 27, 25, 24, 26, 28, 27, 26, 25, 24, 26, 28, 29, 27, 26, 25, 27, 28, 29, 28, 27, 26, 25, 27, 28, 29]
March=   [28, 29, 30, 31, 29, 28, 30, 32, 31, 30, 29, 30, 32, 33, 31, 30, 29, 31, 32, 33, 34, 32, 31, 30, 32, 33, 34, 35, 33, 32, 31]
April=   [33, 34, 35, 36, 34, 33, 35, 37, 36, 35, 34, 36, 38, 37, 36, 35, 34, 36, 38, 39, 37, 36, 35, 37, 38, 39, 40, 38, 37, 36]
May=     [38, 39, 40, 41, 39, 38, 40, 42, 41, 40, 39, 41, 42, 43, 41, 40, 39, 41, 43, 42, 41, 40, 42, 43, 44, 42, 41, 40, 42, 43, 41]
June=    [36, 35, 34, 33, 35, 36, 34, 32, 33, 34, 35, 33, 32, 31, 33, 34, 35, 33, 32, 31, 32, 34, 35, 33, 32, 34, 35, 36, 34, 33]
July=    [31, 30, 29, 28, 30, 31, 29, 27, 28, 29, 30, 28, 27, 29, 30, 31, 29, 28, 27, 29, 30, 31, 29, 28, 27, 29, 30, 31, 28, 27, 29]
August=  [29, 28, 27, 26, 28, 29, 27, 26, 25, 27, 28, 29, 27, 26, 25, 27, 28, 29, 27, 26, 25, 27, 28, 29, 26, 25, 27, 28, 29, 27, 26]
September= [28, 29, 30, 29, 28, 27, 29, 30, 31, 30, 29, 28, 30, 31, 32, 30, 29, 28, 30, 31, 32, 31, 30, 29, 31, 32, 30, 29, 28, 30]
October=   [29, 30, 31, 30, 29, 28, 30, 31, 32, 31, 30, 29, 31, 32, 33, 31, 30, 29, 31, 32, 33, 32, 31, 30, 32, 33, 31, 30, 29, 31, 32]
November=  [27, 28, 29, 28, 27, 26, 28, 29, 30, 29, 28, 27, 29, 30, 31, 29, 28, 27, 29, 30, 31, 30, 29, 28, 30, 31, 29, 28, 27, 29]
December=  [25, 26, 27, 26, 25, 24, 26, 27, 28, 27, 26, 25, 27, 28, 29, 27, 26, 25, 27, 28, 29, 28, 27, 26, 28, 29, 27, 26, 25, 27, 28]
a = np.mean(January)
plt.bar(month[0],a,color = 'pink',label ='January')

b = np.mean(February)
plt.bar(month[1],b,color = 'blue',label ='February')

c = np.mean(March)
plt.bar(month[2],c,color = 'green',label ='March')

d = np.mean(April)
plt.bar(month[3],d,color = 'black',label ='April')

e = np.mean(May)
plt.bar(month[4],np.mean(May),color = 'yellow',label ='May')

f = np.mean(June)
plt.bar(month[5],f,color = 'skyblue',label ='June')

g = np.mean(July)
plt.bar(month[6],g,color = 'orange',label ='July')

h = np.mean(August)
plt.bar(month[7],h,color = 'red',label ='August')

i = np.mean(September)
plt.bar(month[8],i,color = 'green',label ='September')

j = np.mean(October)
plt.bar(month[9],j,color = 'blue',label ='October')

k = np.mean(November)
plt.bar(month[10],np.mean(November),color = 'red',label ='November')

l = np.mean(December)
plt.bar(month[11],l,color = 'olive',label ='December')

plt.title('Average Of the Month')
plt.xlabel('Month')
plt.ylabel('Temperature')
plt.legend()
plt.savefig("Day3/Output/Day3_q9.png", dpi=190, bbox_inches="tight")
plt.show()