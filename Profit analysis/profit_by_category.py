import pandas as pd

df=pd.read_csv("superstore_data.csv", usecols=["Profit", "Category"], encoding='ISO-8859-1')

grouped_category= df.groupby("Category")["Profit"].sum() .reset_index()
print(grouped_category)
