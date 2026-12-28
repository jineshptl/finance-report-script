import pandas as pd

data = pd.read_csv("transactions.csv")
totals = data.groupby("category")["amount"].sum()

print(totals.to_string())
print(f"Total: {data['amount'].sum():.2f}")
