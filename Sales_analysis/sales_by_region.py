import pandas as pd
import matplotlib.pyplot as plt

#printing the dataframe read by pandas, assigning into variable df
df=pd.read_csv("superstore_data.csv" ,usecols= ["Region","Sales"], encoding='ISO-8859-1')

#Grouping the region since it has duplicate values
region_grouped= df.groupby("Region")["Sales"].sum().reset_index()

#assigning x and y columns for the bar graph
x_column= region_grouped["Region"]
y_column= region_grouped["Sales"]


#labelling the chart
plt.xlabel("Region")
plt.ylabel("Sales")
plt.title("Sales by Region")


#plotting the bar graph
plt.bar(region_grouped["Region"], region_grouped["Sales"])
plt.show()




