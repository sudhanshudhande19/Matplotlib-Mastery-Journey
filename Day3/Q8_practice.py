#  🇬🇧 Add data labels (exact value) on top of each bar using plt.text() or ax.bar_label().

import matplotlib.pyplot as plt


matches =['1 matche','2 matche','3 matche','4 matche','5 matche']
runs = [85,68,101,53,130]
plt.bar(matches,runs,label ='Rohit Sharma')

for i in range(len(matches)):
    plt.text(i,runs[i]+10, str(runs[i]),ha='center')
plt.xlabel('5 Matches')
plt.ylabel('Runs Of Match')
plt.title('last 5 matche Scored')
plt.legend()
plt.tight_layout()
plt.savefig("Day3/Output/Day3_q8.png", dpi=150, bbox_inches="tight")
plt.show()