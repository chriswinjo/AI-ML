from numpy import power
import pandas as pd

df=pd.read_csv("aliensben10.csv")



#######set index
df.set_index("Alien", inplace=True)

#print(df.to_string ())

##########selection by column

#print(df["Alien"].to_string())
#print(df[["Alien","Strength"]].to_string())



#######selection by rows

#print(df.loc["Four Arms"].to_string())
#print(df.iloc[0:3].to_string())

#######aggregate functions
###whole data frame

# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.min(numeric_only=True))
#print(df.count())

###single column
# print(df["Strength"].mean())
# print(df["Strength"].sum())
# print(df["Strength"].max())
# print(df["Strength"].min())


    #######group by

#group=df.groupby("Energy")
#print(group["Strength"].mean())

 ###Average Strength by Special Ability
# print(df.groupby("Special_Ability")["Strength"].mean())
# #or
# group = df.groupby("Special_Ability")
# print(group["Strength"].mean())

print(df.groupby("Special_Ability")["Strength"].max())