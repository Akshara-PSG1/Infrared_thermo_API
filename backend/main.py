from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import tensorflow as tf
import joblib

# Load model and scaler
model = tf.keras.models.load_model("Temp_predict.h5")
scaler = joblib.load("scaler.pkl")

app = FastAPI(title="Infrared Temperature Prediction API")

# Define the input data schema
class InputData(BaseModel):
    T_RC1: float
    T_RC_Dry1: float
    T_RC_Wet1: float
    T_RC_Max1: float
    T_LC1: float
    T_LC_Dry1: float
    Gender: int
    Age: float
    Ethnicity: int
    T_atm: float
    Humidity: float
    Distance: float

@app.get("/")
def home():
    return {"message": "Infrared Temperature Prediction API is running!"}

@app.post("/predict")
def predict(data: InputData):
    try:
        # Convert input to array
        X = np.array([[data.T_RC1, data.T_RC_Dry1, data.T_RC_Wet1, data.T_RC_Max1,
                       data.T_LC1, data.T_LC_Dry1, data.Gender, data.Age,
                       data.Ethnicity, data.T_atm, data.Humidity, data.Distance]])
        # Scale
        X_scaled = scaler.transform(X)
        # Predict
        pred = model.predict(X_scaled)
        return {"predicted_temperature": float(pred[0][0])}
    except Exception as e:
        return {"error": str(e)}
