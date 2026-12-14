# Create a real-world stack plot showing a company's revenue breakdown by product line over 6 quarters.

import matplotlib.pyplot as plt

quarters = ["Q1","Q2","Q3","Q4","Q5","Q6"]
electronics = [120,135,150,160,175,190]
software    = [80,95,110,120,130,145]
services    = [60,70,75,85,95,105]
accessories = [40,45,50,55,60,65]

plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#374151",
    "axes.labelcolor": "#e5e7eb",
    "text.color": "#e5e7eb",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
    "grid.color": "#1f2933",
    "font.size": 11,
})


label =['electronics','software','services','accessories']
color =['green','pink','gold','orange']

fig,ax =plt.subplots(figsize=(10,6))
ax.stackplot(quarters,electronics,software,services,accessories,
              labels=label,
              colors=color)
ax.set_title('companys revenue',color='green')
ax.set_xlabel('Quarters')
ax.set_ylabel('Revenue')
ax.grid(True,color='red')
plt.tight_layout()
plt.legend(loc='upper left')
plt.tight_layout()

fig.savefig("Day8/Output/Day8_q4.png", dpi=150, bbox_inches="tight")
plt.close()

print("Saved Day8_q4.png")