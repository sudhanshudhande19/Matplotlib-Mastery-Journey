# 🇬🇧 Create a cumulative histogram (cumulative=True) showing how data accumulates across bins.

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(7)


class_a = np.random.normal(loc=65, scale=8, size=50)
class_b = np.random.normal(loc= 75, scale= 10, size=50)

plt.hist(class_a, bins=12, color="#2ea44f", alpha=0.6, label="Class A", edgecolor="black",cumulative=True)
plt.hist(class_b, bins=12, color="#f87171", alpha=0.6, label="Class B", edgecolor="black",cumulative=True)

plt.title("Marks Distribution: Class A vs Class B")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(alpha=0.3)

plt.savefig("Day3/Output/Day3_q18.png", dpi=190, bbox_inches="tight")
plt.show()