import matplotlib.pyplot as plt

x =  [1,2,3,4,5]
y = [2,4,6,8,10]

plt.plot(x,y)
plt.savefig("Day1/Output/Day1_q1.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q1 done")