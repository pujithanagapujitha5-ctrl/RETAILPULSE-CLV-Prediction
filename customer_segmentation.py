
import pandas as pd

# Load RFM data
rfm = pd.read_csv("reports/rfm_analysis.csv")

# Create RFM scores
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

# Combine RFM scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Customer segmentation
def segment_customer(row):

    if row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Champions"

    elif row["F_Score"] >= 3:
        return "Loyal Customers"

    elif row["R_Score"] >= 3:
        return "Recent Customers"

    else:
        return "At Risk"


rfm["Segment"] = rfm.apply(segment_customer, axis=1)

# Save customer segments
rfm.to_csv("reports/customer_segments.csv", index=False)

print("Customer Segmentation Completed Successfully!")

print("\nSegment Summary:")
print(rfm["Segment"].value_counts())

print("\nFirst 5 Customers:")
print(rfm.head())
