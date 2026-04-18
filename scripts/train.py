import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

from config import MODEL_DIR, DATA_DIR


# ---------------- LOAD DATA ----------------
df = pd.read_csv(DATA_DIR / "telco_churn.csv")


# ---------------- CLEAN ----------------
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)

df.drop("customerID", axis=1, inplace=True)


# ---------------- TARGET ----------------
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})


# ---------------- ENCODING ----------------
df = pd.get_dummies(df, drop_first=True)


# ---------------- SPLIT ----------------
X = df.drop("Churn", axis=1)
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ---------------- SCALING ----------------
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# ---------------- MODEL ----------------
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)


# ---------------- SAVE ----------------
pickle.dump(model, open(MODEL_DIR / "model.pkl", "wb"))
pickle.dump(scaler, open(MODEL_DIR / "scaler.pkl", "wb"))
pickle.dump(X.columns.tolist(), open(MODEL_DIR / "features.pkl", "wb"))

print("✅ Model training complete")
print("📦 Files saved in:", MODEL_DIR)