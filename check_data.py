import pandas as pd

df = pd.read_csv("data/customer_churn_dataset-training-master.csv")

print("Columns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)