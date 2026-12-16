import pandas as pd

# Sales Data - Create chestham
data = {
    'Order ID': [1, 2, 3, 4],
    'Product': ['Product A', 'Product B', 'Product A', 'Product C'],
    'Region': ['South', 'North', 'South', 'West'],
    'Sales': [50000, 40000, 60000, 30000]
}

df = pd.DataFrame(data)

# Save to Data Folder
df.to_csv("Data/Sales_Data.csv", index=False)

print("Total Revenue:", df['Sales'].sum())
print("Total Orders:", len(df))
print("Done! File Created")