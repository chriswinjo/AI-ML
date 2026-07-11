from os import name

import matplotlib.pyplot as plt
import numpy as np  

x=np.array([2002,2003,2004,2005,2006])
y1=np.array([15,18,20,25,3]) 
y2=np.array([5,11,16,15,20])
y3=np.array([10,15,18,20,25])



# plt.plot(x,y)
plt.plot(x,y1,marker=".",markersize=10,markerfacecolor="red",markeredgecolor="blue",linestyle="--",linewidth=2,color="green")
plt.plot(x,y2,marker=".",markersize=10,markerfacecolor="blue",markeredgecolor="red",linestyle="-.",linewidth=2,color="orange")
plt.plot(x,y3,marker=".",markersize=10,markerfacecolor="green",markeredgecolor="black",linestyle=":",linewidth=2,color="purple")

plt.show()

#########or you can use a dictionary to set the line style
year=np.array([2002,2003,2004,2005,2006])
cat=np.array([15,18,20,25,50]) 
dog=np.array([5,11,16,15,20])
rat=np.array([10,15,18,20,25])

line_style=dict(marker=".",markersize=10,markerfacecolor="red",markeredgecolor="blue",linestyle="--",linewidth=2,color="green")


plt.title("Animal Population",fontsize=20,fontweight="bold",color="blue"  )
plt.xlabel("Year",fontsize=15,family="serif",fontweight="bold",color="red")
plt.ylabel("Population",fontsize=15,family="serif" ,fontweight="bold",color="green")    

plt.xticks(year,fontsize=10,fontweight="bold",color="blue") 


plt.plot(year,cat,**line_style)
plt.plot(year,dog,**line_style)
plt.plot(year,rat,**line_style) 

plt.show()


#############   Subplots are a feature in Matplotlib that allows you to create multiple plots within a single figure.

scores=np.array([2,4,6,8,10,12,14,16,18,20,])

figure,axes=plt.subplots(2,2)  # Create a figure with a 2x2 grid of subplots

axes[0, 0].plot(scores,scores*2, color='blue')  # Plot on the first subplot1    
axes[0, 0].set_title('Subplot 1')  # Set the title for the first subplot

axes[0, 1].plot(scores,scores**2, color='green')  
axes[0, 1].set_title('Subplot 2')  

axes[1, 0].plot(scores,scores**3, color='orange')
axes[1, 0].set_title('Subplot 3')   

axes[1, 1].plot(scores,scores**4, color='red')
axes[1, 1].set_title('Subplot 4')



plt.show()  # Display the figure with subplots
