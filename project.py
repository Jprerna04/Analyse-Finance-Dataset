#Step 1: Import req libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Step 2: Load the data
df=pd.read_csv("C:/Users/prern/Downloads/archive (1)/Synthetic_Financial_datasets_log.csv")
print(df.head())   #output 5 rows from set
print(df.info())   #check metadata

#step 3 data cleaning
# handle missing values, correct data type, remove duplicate

print(df.isnull().sum())

df.drop_duplicates(inplace=True) #sirf drop krna h replace ni 

#step 4: transformation: feature engineering
#new column addition
#categorisation- group of numeric data for better analysis

df["amount_category"]=pd.cut(df["amount"], bins=[0, 5000, 10000, 20000], labels=["low", "medium", "high"])
print(df.head())

#step 5: data aggregation- group by or pivot using pandas

transaction_summary=df.groupby("type").agg(
    total_amount=("amount", "sum"),
    avg_amount=("amount", "mean"),
    count_trans=("amount", "count")
).reset_index()

print(transaction_summary)


#step 6 visualization - bar plot, histogram, scatter plot

plt.figure(figsize=(10, 6))
sns.barplot(x="type", y="total_amount", data=transaction_summary)
plt.title("banks data by Prerna")
plt.show()

