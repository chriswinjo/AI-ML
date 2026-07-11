import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

df=pd.read_csv("aliensben10.csv")

speed_count=(df["Speed"].value_counts(ascending=True))  # Count the occurrences of each unique value in the "Speed" column and sort them in ascending order


plt.barh(speed_count.index, speed_count.values, color='blue',height=1.0,edgecolor='black')  # Create a horizontal bar chart with blue bars and 70% opacity
plt.xlabel("Speed")
plt.ylabel("Count")
plt.title("Distribution of Speeds")
plt.show()
