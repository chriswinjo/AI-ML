import pandas as pd

df = pd.read_csv("employe.csv", index_col="Employee_ID")
# print(df.to_string())
#####drop columns
# newdf=df.drop(columns=["Salary"])
# print(newdf.to_string())

###handle missing values
# newdf = df.dropna(subset=["Salary"])
# print(newdf.to_string())

#find missingvalues
# print(df.isnull())
# print(df.isnull().sum())

##remove missing values
# df = df.dropna()
# print(df.to_string())   
##to fill missing values with a specific value
# newdf=df.fillna({"Salary":"None"})
# print(newdf.to_string())



###fix inconstent values
# df["Gender"] = df["Gender"].replace({"M":"Male","F":"Female"})
# print(df.to_string())

####standardise text
df["Name"] = df["Name"].str.title()
print(df.to_string())