# 🇬🇧 Plot a real-world bar chart showing the number of runs scored by a batsman in his last 5 cricket matches.
import matplotlib.pyplot as plt


matches =['1 matche','2 matche','3 matche','4 matche','5 matche']
runs = [85,68,101,53,130]
plt.bar(matches,runs,label ='Rohit Sharma')
plt.xlabel('5 Matches')
plt.ylabel('Runs Of Match')
plt.title('last 5 matche Scored')
plt.legend()
plt.tight_layout()
plt.savefig("Day3/Output/Day3_q7.png", dpi=150, bbox_inches="tight")
plt.show()