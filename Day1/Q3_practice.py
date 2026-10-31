import matplotlib.pyplot as plt
import numpy as np

x= np.linspace(0,10,100)
y = np.sin(x)

plt.plot(x,y, color ='green',linewidth = 3)
plt.title("Sine Curve")
plt.xlabel("x")
plt.ylabel("Sin(x)")
plt.legend()

plt.savefig("Day1/Output/Day1_q3.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q3 done")