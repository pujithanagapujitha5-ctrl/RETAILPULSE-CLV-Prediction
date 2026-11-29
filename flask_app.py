
from flask import Flask, render_template, request, send_file
import pandas as pd
import numpy as np
import joblib
import os
from io import BytesIO

app = Flask(__name__)

# Load trained model and reference data
model = joblib.load("models/clv_model.pkl")
reference = pd.read_csv("reports/clv_customer_features.csv")

FEATURES = [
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


# RFM scoring function
def get_score(value, column, reverse=False):
    values = reference[column].dropna()

    quantiles = values.quantile(
        [0.2, 0.4, 0.6, 0.8]
    ).values

    score = int(
        np.searchsorted(
            quantiles, value, side="right"
        ) + 1
    )

    if reverse:
        score = 6 - score

    return max(1, min(5, score))


# Prepare customer features
def prepare_customer(data):
    recency = float(data["Recency"])
    frequency = float(data["Frequency"])
    monetary = float(data["Monetary"])
    quantity = float(data["TotalQuantity"])
    tenure = float(data["CustomerTenure"])

    if min(recency, frequency, monetary, quantity, tenure) < 0:
        raise ValueError("Values cannot be negative.")

    features = {
        "Recency": recency,
        "Frequency": frequency,
        "Monetary": monetary,
        "TotalQuantity": quantity,
        "AvgOrderValue": monetary / max(frequency, 1),
        "LogMonetary": np.log1p(monetary),
        "CustomerTenure": tenure,
        "RecencyScore": get_score(
            recency, "Recency", reverse=True
        ),
        "FrequencyScore": get_score(
            frequency, "Frequency"
        ),
        "MonetaryScore": get_score(
            monetary, "Monetary"
        )
    }

    return pd.DataFrame([features])[FEATURES]


# Home page and individual prediction
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            data = {
                "Recency": request.form["recency"],
                "Frequency": request.form["frequency"],
                "Monetary": request.form["monetary"],
                "TotalQuantity": request.form["quantity"],
                "CustomerTenure": request.form["tenure"]
            }

            X = prepare_customer(data)
            result = model.predict(X)[0]

            prediction = max(
                0, float(np.expm1(result))
            )

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )


# Batch CSV prediction
@app.route("/batch", methods=["POST"])
def batch():
    try:
        file = request.files.get("file")

        if not file or not file.filename.lower().endswith(".csv"):
            return "Please upload a CSV file."

        df = pd.read_csv(file)

        required = [
            "Recency",
            "Frequency",
            "Monetary",
            "TotalQuantity",
            "CustomerTenure"
        ]

        if not all(col in df.columns for col in required):
            return "CSV is missing required columns."

        if df[required].isnull().any().any():
            return "CSV contains missing values."

        predictions = []

        for _, row in df.iterrows():
            X = prepare_customer(row)
            result = model.predict(X)[0]

            predictions.append(
                max(0, float(np.expm1(result)))
            )

        df["Predicted_CLV"] = predictions

        output = BytesIO()
        df.to_csv(output, index=False)
        output.seek(0)

        return send_file(
            output,
            mimetype="text/csv",
            as_attachment=True,
            download_name="batch_predictions.csv"
        )

    except Exception as e:
        return f"Error: {str(e)}"


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True, port=5001)
