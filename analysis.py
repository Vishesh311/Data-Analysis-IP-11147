import pandas as pd

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt

# Read Excel file
df = pd.read_excel("sales_data.xlsx")

# Remove empty rows
df = df.dropna()

# Rename columns
df.columns = ['Product', 'Sales']

# Remove unwanted header row
df = df[df['Product'] != 'Row Labels']

# Convert Sales to number
df['Sales'] = pd.to_numeric(df['Sales'])

# -------- BAR CHART --------
df.plot(x='Product', y='Sales', kind='bar')

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.savefig("sales_chart.png")
plt.close()

print("Chart created successfully")