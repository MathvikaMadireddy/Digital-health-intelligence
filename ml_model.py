import os
import numpy as np
import tensorflow as tf

MODEL_PATH = os.getenv("MODEL_PATH", "health_model.h5")
model = tf.keras.models.load_model(MODEL_PATH)

def predict_health(features):
    input_data = np.array([[
        features.get("heart_rate", 70),
        features.get("blood_sugar", 100.0),
        features.get("oxygen_saturation", 95.0),
        features.get("temperature", 36.5)
    ]], dtype=float)

    prediction = model.predict(input_data)[0][0]
    pred_text = "High Risk" if prediction >= 0.5 else "Low Risk"
    return {"prediction": pred_text, "confidence": float(prediction)}