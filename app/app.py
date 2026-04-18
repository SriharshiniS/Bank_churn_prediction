from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle
import os

from config import MODEL_DIR
from app.db import init_db, insert_prediction

app = Flask(__name__)
init_db()

# Load artifacts
model = pickle.load(open(MODEL_DIR / "model.pkl", "rb"))
scaler = pickle.load(open(MODEL_DIR / "scaler.pkl", "rb"))
features = pickle.load(open(MODEL_DIR / "features.pkl", "rb"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.form.to_dict()

        # Convert to DataFrame
        input_df = pd.DataFrame([data])

        # Convert numeric fields if needed
        for col in input_df.columns:
            input_df[col] = pd.to_numeric(input_df[col], errors="ignore")

        # One-hot encode like training
        input_df = pd.get_dummies(input_df)

        # Align with training features
        input_df = input_df.reindex(columns=features, fill_value=0)

        # Scale
        scaled = scaler.transform(input_df)

        prediction = model.predict(scaled)[0]

        result = "🚨 CUSTOMER WILL CHURN" if prediction == 1 else "✅ CUSTOMER SAFE"

        return render_template("index.html", prediction_text=result)

    except Exception as e:
        return render_template("index.html", prediction_text=f"Error: {str(e)}")


# Render compatibility
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)