import pandas as pd

df = pd.read_csv("sales.csv")
summary = df.groupby("region")["revenue"].sum().reset_index()

print("--- Revenue by Region ---")
print(summary.to_string(index=False))