# Plot a pie chart with a legend placed outside the chart instead of labels on the slices.


import matplotlib.pyplot as plt

monthly = ['sleep','work','study','leisure']
budget = [3,2,1.5,2]
color =['skyblue','red','pink','green']

plt.pie(budget,colors=color,autopct='%1.1f%%',wedgeprops={'edgecolor' :'blue','linewidth' :2,'linestyle' :'-.'})
plt.title('Daily activities ')
plt.savefig("Day4/Output/Day4_q18.png", dpi=190, bbox_inches="tight")
plt.legend(monthly)
plt.show()