
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import joblib
import os

from sklearn.pipeline import Pipeline

os.makedirs("reports", exist_ok=True)

print("Creating RETAILPULSE visualizations...")

# ---------------------------------
# 1. CUSTOMER SEGMENTATION
# ---------------------------------

df = pd.read_csv("reports/customer_segments.csv")

plt.figure(figsize=(9, 5))
df["Segment"].value_counts().plot(kind="bar")
plt.title("Customer Segmentation Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/customer_segments.png", dpi=300)
plt.close()

# ---------------------------------
# 2. MONETARY DISTRIBUTION
# ---------------------------------

plt.figure(figsize=(9, 5))
plt.hist(df["Monetary"], bins=30)
plt.title("Historical Monetary Distribution")
plt.xlabel("Monetary Value")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("reports/monetary_distribution.png", dpi=300)
plt.close()

# ---------------------------------
# 3. RECENCY VS FREQUENCY
# ---------------------------------

plt.figure(figsize=(9, 5))
plt.scatter(df["Recency"], df["Frequency"], alpha=0.5)
plt.title("Recency vs Frequency")
plt.xlabel("Recency (Days)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("reports/recency_frequency.png", dpi=300)
plt.close()

# ---------------------------------
# 4. MODEL COMPARISON
# ---------------------------------

comparison = pd.read_csv("reports/model_comparison.csv")

plt.figure(figsize=(9, 5))
plt.bar(comparison["Model"], comparison["Test_R2"])
plt.title("Model Performance Comparison (Test R2)")
plt.xlabel("Machine Learning Model")
plt.ylabel("R2 Score")
plt.ylim(0, 1.05)
plt.tight_layout()
plt.savefig("reports/model_comparison.png", dpi=300)
plt.close()

# ---------------------------------
# 5. FEATURE IMPORTANCE
# ---------------------------------

features_df = pd.read_csv("reports/clv_customer_features.csv")

feature_columns = [
    "Recency",
    "Frequency",
    "Monetary",
    "TotalQuantity",
    "AvgOrderValue",
    "LogMonetary",
    "CustomerTenure",
    "RecencyScore",
    "FrequencyScore",
    "MonetaryScore"
]

model = joblib.load("models/clv_model.pkl")

trained_model = model.named_steps["model"]

importance = trained_model.feature_importances_

importance_df = pd.DataFrame({
    "Feature": feature_columns,
    "Importance": importance
}).sort_values("Importance", ascending=True)

plt.figure(figsize=(9, 6))
plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)
plt.title("Feature Importance Analysis")
plt.xlabel("Importance")
plt.ylabel("Features")
plt.tight_layout()
plt.savefig("reports/feature_importance.png", dpi=300)
plt.close()

# ---------------------------------
# 6. ACTUAL VS PREDICTED
# ---------------------------------

predictions = pd.read_csv("reports/clv_predictions.csv")

plt.figure(figsize=(8, 6))
plt.scatter(
    predictions["Actual_CLV"],
    predictions["Predicted_CLV"],
    alpha=0.5
)

min_value = min(
    predictions["Actual_CLV"].min(),
    predictions["Predicted_CLV"].min()
)

max_value = max(
    predictions["Actual_CLV"].max(),
    predictions["Predicted_CLV"].max()
)

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--"
)

plt.title("Actual vs Predicted CLV")
plt.xlabel("Actual CLV")
plt.ylabel("Predicted CLV")
plt.tight_layout()
plt.savefig("reports/actual_vs_predicted.png", dpi=300)
plt.close()

# ---------------------------------
# 7. RESIDUAL PLOT
# ---------------------------------

residuals = (
    predictions["Actual_CLV"] -
    predictions["Predicted_CLV"]
)

plt.figure(figsize=(9, 5))
plt.scatter(
    predictions["Predicted_CLV"],
    residuals,
    alpha=0.5
)

plt.axhline(y=0, linestyle="--")
plt.title("Residual Analysis")
plt.xlabel("Predicted CLV")
plt.ylabel("Residuals")
plt.tight_layout()
plt.savefig("reports/residual_plot.png", dpi=300)
plt.close()

# ---------------------------------
# 8. CLV DISTRIBUTION
# ---------------------------------

plt.figure(figsize=(9, 5))
plt.hist(
    features_df["CLV"],
    bins=30
)

plt.title("Weighted CLV Distribution")
plt.xlabel("Weighted CLV")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("reports/clv_distribution.png", dpi=300)
plt.close()

# ---------------------------------
# 9. CORRELATION HEATMAP
# ---------------------------------

numeric_df = features_df[feature_columns + ["CLV"]]

correlation = numeric_df.corr()

plt.figure(figsize=(11, 8))

plt.imshow(correlation, aspect="auto")
plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45,
    ha="right"
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Customer Features Correlation Heatmap")
plt.tight_layout()
plt.savefig("reports/correlation_heatmap.png", dpi=300)
plt.close()

# ---------------------------------
# COMPLETED
# ---------------------------------

print("\nAll 9 visualizations created successfully!")

print("\nCharts saved in reports folder:")
print("1. customer_segments.png")
print("2. monetary_distribution.png")
print("3. recency_frequency.png")
print("4. model_comparison.png")
print("5. feature_importance.png")
print("6. actual_vs_predicted.png")
print("7. residual_plot.png")
print("8. clv_distribution.png")
print("9. correlation_heatmap.png")
