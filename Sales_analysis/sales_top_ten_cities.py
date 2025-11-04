import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("superstore_data.csv" ,usecols= ["City","Sales"], encoding='ISO-8859-1')

#printing out the cities
city= df["City"]
print(city)

#Grouping the cities since it has duplicate values
#Sorting the cities from the larget to the smallest by sales and isolating the top 10 cities
grouped_cities=df.groupby("City")["Sales"].sum() .reset_index().sort_values(by="Sales", ascending=False).head(10)

#printing out the grouped cities and sales for the top ten cities
print(grouped_cities["City"])
print(grouped_cities["Sales"])



#labelling the axis using matplotlib.pyplot and displaying it
plt.xlabel("City")
plt.ylabel("Sales")
plt.title("Top Ten Cities by Sales")
plt.grid(color="green", linewidth=0.2 ,axis="y")
plt.bar(grouped_cities["City"], grouped_cities["Sales"])
plt.show()
