#Rank sub-category of product by their delays in delivery
import pandas as pd

df=pd.read_csv("superstore_data.csv", usecols=["Sub-Category", "Order Date","Ship Date"], encoding="ISO-8859-1")

#Converting the date columns to datetime format
df["Ship Date"]=pd.to_datetime(df["Ship Date"])
df["Order Date"]=pd.to_datetime(df["Order Date"])

#Getting the number of days the order delayed before shipping
df["Delay"]= df["Ship Date"]- df["Order Date"]
print(df["Delay"])

#Getting the average of the delay in days for each sub-categories
delay_by_subcategory=df.groupby("Sub-Category")["Delay"].mean().sort_values(ascending=False).reset_index()
print("\n---------------------------")
print(delay_by_subcategory)

#Displaying the most delayed sub-categories
print("\n---------------------------")
print("The following products experienced the most delays in shipping:\n", delay_by_subcategory.head(6))





