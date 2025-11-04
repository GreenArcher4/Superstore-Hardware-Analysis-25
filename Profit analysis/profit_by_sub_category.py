import pandas as pd

df=pd.read_csv("superstore_data.csv", usecols=["Profit", "Sub-Category"], encoding='ISO-8859-1')

grouped_category= df.groupby("Sub-Category")["Profit"].sum() .reset_index()
print(grouped_category)
