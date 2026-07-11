import matplotlib.pyplot as plt
import numpy as np  

#grid() help to add grid lines to the plot. It can be used to improve the readability of the plot
#  by providing reference lines for the data points.     

x=np.array([1,2,3,4,5,6,7,8,9,10])
y=np.array([5,10,15,20,25,30,35,40,45,50])
plt.grid(  )  # Add grid lines to the plot


plt.plot(x,y)
plt.show()

########Bar chart is a graphical representation of data that uses rectangular bars to represent the 
# values of different categories. The length of each bar corresponds to the value it represents, making 
# it easy to compare different categories visually. Bar charts can be displayed vertically or 
# horizontally and are commonly used in data analysis and visualization to present categorical data.

categories = np.array(['grains', 'fruits', 'vegetables', 'dairy', 'meat'])
values = np.array([4, 1, 3, 5, 20]) 

plt.bar(categories, values, color='blue', alpha=0.7)  # Create a bar chart with blue bars and 70% opacity
plt.title("nutritional value of food",fontsize=20,fontweight="bold",color="blue")  # Set the title of the plot with specified font size, weight, and color
plt.xlabel("Food Categories",fontsize=15,family="serif",fontweight="bold",color="red")  # Set the x-axis label with specified font size, family, weight, and color      
plt.ylabel("Value",fontsize=15,family="serif",fontweight="bold",color="red")  # Set the y-axis label with specified font size, family, weight, and color
plt.show()

#######pie chart is a circular statistical graphic that is divided into slices
#  to illustrate numerical proportions. Each slice of the pie represents a category's 
# contribution to the whole, with the size of each slice corresponding to its percentage or 
# proportion of the total. Pie charts are commonly used to visualize data distributions and 
# compare parts of a whole. 

states=np.array(['kerala','tamilnadu','karnataka','maharashtra','gujarat'])
rainfall=np.array([104, 120, 90, 80, 70])
plt.pie(rainfall, labels=states,
                  autopct='%1.1f%%', 
                  startangle=90,
                 colors=['blue', 'green', 'orange', 'red', 'purple'],
                 explode=(0.1, 0, 0, 0, 0),
                 shadow=True)  # Create a pie chart with specified labels, percentage display, starting angle, and colors
plt.title("Rainfall Distribution in Indian States",fontsize=20,fontweight="bold",color="blue")  # Set the title of the plot with specified font size, weight, and color
plt.show()

#######scatter plot is a type of data visualization that uses
#  points to represent individual data points on a two-dimensional 
# graph. Each point's position is determined by its values on the 
# x and y axes, allowing for the visualization of relationships,
#  patterns, and trends between two variables. Scatter plots are 
# commonly used in statistics and data analysis to explore correlations and distributions. 

plt.scatter(x, y, color='blue', alpha=0.7)  # Create a scatter plot with blue points and 70% opacity
plt.title("Scatter Plot", fontsize=20, fontweight="bold", color="blue")
plt.xlabel("X Values" )
plt.ylabel("Y Values")
plt.show()

###########  histogram is a graphical representation of the 

# distribution of numerical data. It consists of a series 
# of bars, where each bar represents a range (or bin) of values,
#  and the height of the bar indicates the frequency or count of
#  data points that fall within that range. Histograms are commonly 
# used in statistics and data analysis to visualize the underlying 
# distribution of a dataset and identify patterns, trends, and outliers. 

scores =np.random.normal(loc=75, scale=10, size=100)  # Generate 100 random scores from a normal distribution with mean 75 and standard deviation  10
scores=np.clip(scores, 0, 100)  # Clip the scores to ensure they fall within the range of 0 to 100
plt.hist(scores,edgecolor='black', bins=10, color='blue', alpha=0.7)  # Create a histogram with specified edge color, number of bins, bar color, and opacity
plt.title("Distribution of Student Scores", fontsize=20, fontweight="bold", color="blue")
plt.xlabel("Scores", fontsize=15, family="serif", fontweight="bold", color="red")  # Set the x-axis label with specified font size, family, weight, and color
plt.ylabel("Frequency", fontsize=15, family="serif", fontweight="bold", color="red")  # Set the y-axis label with specified font size, family, weight, and color
plt.show()