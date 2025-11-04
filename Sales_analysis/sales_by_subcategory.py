import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("superstore_data.csv" ,usecols= ["Sub-Category","Sales"], encoding='ISO-8859-1')

#printing out sub-categories
sub_category= df["Sub-Category"]
#print(sub_category)

#grouping sub-categories since they have duplicate values
#Sorting them in descending order and isolating the top 5 sub-categories by sales
grouped_sub_category=df.groupby("Sub-Category")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False).head()

#printing the grouped Sub-Category only
print(grouped_sub_category["Sub-Category"])

#Labelling and plotting the chart using matplotlib.pyplot
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.title("Top Five Sub-Categories by Sales")
plt.grid(color="hotpink", linewidth=0.2)
plt.bar(grouped_sub_category["Sub-Category"], grouped_sub_category["Sales"])
plt.show()