
import os
import warnings
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

warnings.filterwarnings("ignore")

# ---------------------------------
# 1. LOAD DATA
# ---------------------------------

df = pd.read_csv("dataset/cleaned_online_retail.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["CustomerID", "InvoiceNo", "InvoiceDate"])

# ---------------------------------
# 2. CUSTOMER LEVEL FEATURES
# ---------------------------------

customer_data = df.groupby("CustomerID").agg(
    FirstPurchase=("InvoiceDate", "min"),
    LastPurchase=("InvoiceDate", "max"),
    Frequency=("InvoiceNo", "nunique"),
    TotalQuantity=("Quantity", "sum"),
    Monetary=("TotalAmount", "sum")
).reset_index()

snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

customer_data["Recency"] = (
    snapshot_date - customer_data["LastPurchase"]
).dt.days

customer_data["CustomerTenure"] = (
    customer_data["LastPurchase"] -
    customer_data["FirstPurchase"]
).dt.days + 1

customer_data["AvgOrderValue"] = (
    customer_data["Monetary"] /
    customer_data["Frequency"].replace(0, 1)
)

customer_data["LogMonetary"] = np.log1p(
    customer_data["Monetary"].clip(lower=0)
)

# ---------------------------------
# 3. RFM SCORES
# ---------------------------------

def create_score(series, reverse=False):
    ranked = series.rank(method="first", ascending=not reverse)
    return pd.qcut(
        ranked,
        q=5,
        labels=[1, 2, 3, 4, 5]
    ).astype(int)

customer_data["RecencyScore"] = create_score(
    customer_data["Recency"], reverse=True
)

customer_data["FrequencyScore"] = create_score(
    customer_data["Frequency"]
)

customer_data["MonetaryScore"] = create_score(
    customer_data["Monetary"]
)

# ---------------------------------
# 4. WEIGHTED CLV TARGET
# ---------------------------------

customer_data["RecencyFactor"] = (
    1 / (1 + customer_data["Recency"] / 365)
)

customer_data["CLV"] = (
    customer_data["Monetary"]
    * customer_data["RecencyFactor"]
    * np.log1p(customer_data["Frequency"])
)

customer_data["LogCLV"] = np.log1p(
    customer_data["CLV"].clip(lower=0)
)

# ---------------------------------
# 5. FEATURES AND TARGET
# ---------------------------------

features = [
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

X = customer_data[features].replace(
    [np.inf, -np.inf], np.nan
).fillna(0)

y = customer_data["LogCLV"]

# ---------------------------------
# 6. TRAIN TEST SPLIT
# ---------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

cv = KFold(n_splits=3, shuffle=True, random_state=42)

# ---------------------------------
# 7. GRADIENT BOOSTING MODEL
# ---------------------------------

gb_pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", GradientBoostingRegressor(random_state=42))
])

gb_params = {
    "model__n_estimators": [100, 150],
    "model__learning_rate": [0.05, 0.1],
    "model__max_depth": [2, 3]
}

gb_search = GridSearchCV(
    gb_pipeline,
    gb_params,
    cv=cv,
    scoring="r2",
    n_jobs=-1
)

print("Training Gradient Boosting...")
gb_search.fit(X_train, y_train)

# ---------------------------------
# 8. XGBOOST MODEL
# ---------------------------------

results = []

results.append({
    "Model": "Gradient Boosting",
    "Search": gb_search
})

try:
    from xgboost import XGBRegressor

    xgb_pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", XGBRegressor(
            objective="reg:squarederror",
            random_state=42,
            n_jobs=-1
        ))
    ])

    xgb_params = {
        "model__n_estimators": [100, 150],
        "model__learning_rate": [0.05, 0.1],
        "model__max_depth": [3, 5]
    }

    xgb_search = GridSearchCV(
        xgb_pipeline,
        xgb_params,
        cv=cv,
        scoring="r2",
        n_jobs=-1
    )

    print("Training XGBoost...")
    xgb_search.fit(X_train, y_train)

    results.append({
        "Model": "XGBoost",
        "Search": xgb_search
    })

except ImportError:
    print("XGBoost not installed. Install it using:")
    print("py -3.13 -m pip install xgboost")

# ---------------------------------
# 9. MODEL EVALUATION
# ---------------------------------

evaluation = []
best_model = None
best_r2 = -float("inf")
best_name = ""

for item in results:

    name = item["Model"]
    search = item["Search"]

    predictions = search.predict(X_test)

    r2 = r2_score(y_test, predictions)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    evaluation.append({
        "Model": name,
        "CV_R2_Mean": search.best_score_,
        "CV_R2_Std": search.cv_results_[
            "std_test_score"
        ][search.best_index_],
        "Test_R2": r2,
        "MAE": mae,
        "RMSE": rmse
    })

    print("\n", name)
    print("Best Parameters:", search.best_params_)
    print("CV R2 Mean:", round(search.best_score_, 4))
    print("CV R2 Std:", round(
        search.cv_results_["std_test_score"][search.best_index_], 4
    ))
    print("Test R2:", round(r2, 4))
    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))

    if r2 > best_r2:
        best_r2 = r2
        best_model = search.best_estimator_
        best_name = name
        best_predictions = predictions

# ---------------------------------
# 10. SAVE MODEL AND RESULTS
# ---------------------------------

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

joblib.dump(best_model, "models/clv_model.pkl")

pd.DataFrame(evaluation).to_csv(
    "reports/model_comparison.csv",
    index=False
)

prediction_results = pd.DataFrame({
    "CustomerID": customer_data.loc[
        y_test.index, "CustomerID"
    ].values,
    "Actual_CLV": np.expm1(y_test.values),
    "Predicted_CLV": np.expm1(best_predictions)
})

prediction_results.to_csv(
    "reports/clv_predictions.csv",
    index=False
)

customer_data.to_csv(
    "reports/clv_customer_features.csv",
    index=False
)

print("\n--------------------------------")
print("CLV MODEL TRAINING COMPLETED")
print("--------------------------------")
print("Best Model:", best_name)
print("Best Test R2:", round(best_r2, 4))
print("Model saved: models/clv_model.pkl")
print("Reports saved in reports folder")
