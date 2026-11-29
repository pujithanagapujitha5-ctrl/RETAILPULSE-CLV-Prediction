
import pandas as pd

# Load dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

print("Original Dataset Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Remove invalid quantity and price values
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Save cleaned dataset
df.to_csv("dataset/cleaned_online_retail.csv", index=False)

print("Cleaned Dataset Shape:", df.shape)
print("Data Cleaning Completed Successfully!")
