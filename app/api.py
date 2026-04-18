from flask import Flask, request, jsonify
import numpy as np
import pickle
from db import insert_prediction

app = Flask(__name__)

model = pickle.load(open("model/model.pkl", "rb"))
scaler = pickle.load(open("model/scaler.pkl", "rb"))


@app.route("/predict_api", methods=["POST"])
def predict_api():

    data = request.json

    features = np.array([
        data["CreditScore"],
        data["Age"],
        data["Tenure"],
        data["Balance"],
        data["NumOfProducts"],
        data["IsActiveMember"]
    ]).reshape(1, -1)

    scaled = scaler.transform(features)

    prediction = model.predict(scaled)[0]

    insert_prediction(data, int(prediction))

    return jsonify({
        "churn": bool(prediction),
        "risk": "HIGH" if prediction == 1 else "LOW"
    })


if __name__ == "__main__":
    app.run(port=5001, debug=True)