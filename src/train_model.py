import pandas as pd
import joblib
import os

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Create models folder if not exists
os.makedirs("../models", exist_ok=True)

# LOAD DATA

df = pd.read_csv("../data/customer_churn_prediction_dataset.csv")

if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors='coerce')
df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

# ENCODING

encoders = {}

for column in df.columns:
    if df[column].dtype == "object":
        le = LabelEncoder()
        df[column] = le.fit_transform(df[column])
        encoders[column] = le

# SPLIT DATA

X = df.drop("Churn", axis=1)
y = df["Churn"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# TRAIN MODEL

model = RandomForestClassifier()
model.fit(X_train, y_train)

print("Model Training Completed ")

# SAVE MODEL

joblib.dump(model, "../models/churn_model.pkl")
joblib.dump(scaler, "../models/scaler.pkl")
joblib.dump(encoders, "../models/encoders.pkl")

print("Model Saved Successfully in models/ folder ")
