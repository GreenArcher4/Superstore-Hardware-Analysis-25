import pandas as pd

df= pd.read_csv("superstore_data.csv" ,usecols=["Order ID", "Order Date"], encoding='ISO-8859-1')

#Increasing the displayable number of rows since the default maximum is 60
#pd.options.display.max_rows=9999
#print(df.duplicated())

#df.drop_duplicates(inplace = True)
#print(df.to_string())

#grouping similar order dates and counting the number of orders for each date
grouped_order_day= df.groupby("Order Date")["Order ID"].count().reset_index()
print(grouped_order_day)
