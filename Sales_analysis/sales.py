import pandas as pd
import matplotlib.pyplot as plt

#setting the max rows to display in the data frame
pd.options.display.max_rows=9999

#printing out the column names and assigning an index
col_name= ['Row ID', 'Order ID', 'Order Date', 'Ship Date', 'Ship Mode',
       'Customer ID', 'Customer Name', 'Segment', 'Country', 'City', 'State',
       'Postal Code', 'Region', 'Product ID', 'Category', 'Sub-Category',
       'Product Name', 'Sales', 'Quantity', 'Discount', 'Profit']
col_index= pd.Series(col_name)
print(col_index)

#printing the dataframe read by pandas, assigning into variable df
df=pd.read_csv("superstore_data.csv", encoding='ISO-8859-1')




