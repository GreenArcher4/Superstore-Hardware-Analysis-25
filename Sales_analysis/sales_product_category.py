import pandas as pd
import matplotlib.pyplot as plt

#printing the dataframe read by pandas, assigning into variable df and isolating the needed columns
df=pd.read_csv("superstore_data.csv" ,usecols= ["Category","Sales"], encoding='ISO-8859-1')

#Grouping the region since it has duplicate values
region_grouped= df.groupby("Category")["Sales"].sum().reset_index()

#labelling the chart
plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Sales by Category")


#plotting the line graph
plt.bar(region_grouped["Category"], region_grouped["Sales"])
plt.grid(color="green", linewidth=0.2)
plt.show()




