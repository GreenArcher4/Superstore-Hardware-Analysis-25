import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("superstore_data.csv", usecols=["Ship Mode"], encoding="ISO-8859-1")

#Counting the occurrences of each shipping mode into its own categories
Ship_mode_count=df["Ship Mode"].value_counts()
print(Ship_mode_count)

#Plotting a pie chart to visualize the ranking of shipping modes by popularity
myColors = ['blue', 'hotpink', 'red', 'green']
plt.pie(Ship_mode_count, labels=Ship_mode_count.index, colors=myColors, autopct='%1.1f%%')
plt.title("Ranking shipping Mode by Popularity")
plt.show()
