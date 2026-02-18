import pandas as pd
import joblib

def predict_customer(input_data):

    model = joblib.load("models/churn_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    encoders = joblib.load("models/encoders.pkl")

    df = pd.DataFrame([input_data])

    for column in df.columns:
        if column in encoders:
            df[column] = encoders[column].transform(df[column])

    scaled = scaler.transform(df)

    prediction = model.predict(scaled)
    probability = model.predict_proba(scaled)[0][1]

    return prediction[0], probability
