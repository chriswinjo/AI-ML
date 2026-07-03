import pandas as pd

#print(pd.__version__)


# data= [10, 20, 30, 40, 50]
# data2= ["A","B","C","D","E"]

# series = pd.Series(data)
# series = pd.Series(data,index=["a","b","c","d","e"])

# series2 = pd.Series(data2)

# print(series)
# print(series2)

# print(series.loc["a"])


calories = {"day1": 420, "day2": 380, "day3": 390}
ser= pd.Series(calories)

###############DATAFRAME ################

D={"Name": ["Alice", "Bob", "Claire"], "Age": [25, 30, 27]}
df = pd.DataFrame(D,index=["rank1", "rank2", "rank3"])
print(df)

#new column
df["gender"] = ["F", "M", "F"]
print(df)

#new row
new_row = pd.DataFrame([{"Name": "David", "Age": 35, "gender": "M"}],index=["rank4"])  
df = pd.concat([df, new_row])
print(df) 

#add new rows
new_rows = pd.DataFrame([{"Name": "Eve", "Age": 28, "gender": "F"}, {"Name": "Frank", "Age": 32, "gender": "M"}], index=["rank5", "rank6"])
df=pd.concat([df, new_rows])
print(df)