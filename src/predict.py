import joblib
import pandas as pd

# Load model and columns
model, columns = joblib.load("../models/model.pkl")

def predict_delay(input_dict):
    df = pd.DataFrame([input_dict])

    # Ensure same column order
    df = df.reindex(columns=columns, fill_value=0)

    prediction = model.predict(df)
    return prediction[0]