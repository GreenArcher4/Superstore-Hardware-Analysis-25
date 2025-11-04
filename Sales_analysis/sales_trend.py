import pandas as pd
import matplotlib.pyplot as plt

#printing the dataframe read by pandas, assigning into variable df
df=pd.read_csv("superstore_data.csv" ,usecols= ["Region","Sales"], encoding='ISO-8859-1')

#Grouping similar regions since it has duplicates but summing up the different sales values
region_grouped= df.groupby("Region")["Sales"].sum().reset_index()


#labelling the chart
plt.xlabel("Region")
plt.ylabel("Sales")
plt.title("Sales trends by Region")


#plotting the line graph using the new grouped data 
plt.plot(region_grouped["Region"], region_grouped["Sales"])
plt.grid(color="green", linewidth=0.2)
plt.show()




