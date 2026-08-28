import matplotlib.pyplot as plt

sub = ['Java','Python','HTML','JS','SQL']
Ayush =[90,83,65,43,70]
Omkar =[70,55,69,85,94]

plt.plot(sub,Ayush, color ='blue',marker ='o',label ='Ayush')
plt.plot(sub,Omkar,color ='yellow',marker ='s',label='Omkar')

plt.title("Comparsion The Marks")
plt.xlabel('5 Subject')
plt.ylabel(' Ayush And Omkar')
plt.legend()
plt.savefig("Day2/Output/Day2_q7.png", dpi=150, bbox_inches="tight")
plt.show()