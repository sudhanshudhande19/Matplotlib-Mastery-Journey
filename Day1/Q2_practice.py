import matplotlib.pyplot as plt


x = [1,2,3,4,5]
y = [1,4,6,8,10]

plt.title("MATPLOTLIB")
plt.xlabel("Year")
plt.ylabel("Runs")

# save the output in output Folder name
plt.savefig("Day1/Output/Day1_q2.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q2 done")