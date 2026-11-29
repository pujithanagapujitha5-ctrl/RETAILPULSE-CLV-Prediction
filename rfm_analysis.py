
import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_online_retail.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate total amount
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

# Set reference date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Perform RFM Analysis
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalAmount": "sum"
})

# Rename columns
rfm.columns = ["Recency", "Frequency", "Monetary"]

# Save RFM dataset
os.makedirs("reports", exist_ok=True)
rfm.to_csv("reports/rfm_analysis.csv")

print("RFM Analysis Completed Successfully!")
print(rfm.head())
print("Total Customers:", len(rfm))
