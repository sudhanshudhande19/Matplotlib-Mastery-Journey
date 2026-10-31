import matplotlib.pyplot as plt

# Custom dataset: Weekly temperature (in Celsius) for two cities
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
nagpur_temp = [34, 35, 33, 36, 37, 35, 34]
pune_temp = [28, 27, 29, 28, 30, 29, 27]

plt.plot(days, nagpur_temp, color="orange", marker="o", linewidth=2, label="Nagpur")
plt.plot(days, pune_temp, color="green", marker="s", linewidth=2, label="Pune")

plt.title("Weekly Temperature Comparison")
plt.xlabel("Day of the Week")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(alpha=0.3)

plt.savefig("Day1/Output/Day1_q6.png", dpi=150, bbox_inches="tight")
plt.close()
print("Q6 done")