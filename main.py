from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from backend.database import users_col, health_data_col, predictions_col
from backend.train_model import predict_health

app = FastAPI(title="Digital Health API", version="1.0")

# ✅ Data model for incoming health data
class HealthData(BaseModel):
    user_id: str
    heart_rate: int
    blood_sugar: float
    oxygen_saturation: int
    temperature: float

# ✅ POST endpoint for prediction
@app.post("/predict")
def get_prediction(data: HealthData):
    # Run ML model
    result = predict_health(data.dict())

    # Save prediction to DB
    prediction_doc = {
        "user_id": data.user_id,
        "timestamp": datetime.now().isoformat(),
        "model_version": "v1.0",
        "prediction": result["prediction"],
        "confidence_score": result["confidence"],
    }

    try:
        predictions_col.insert_one(prediction_doc)
    except Exception as e:
        print(f"⚠ DB Insert Skipped: {e}")  # Optional debug message

    return prediction_doc

# ✅ GET endpoint for user profile + health records
@app.get("/user/{user_id}")
def get_user_data(user_id: str):
    user = users_col.find_one({"_id": user_id}, {"_id": 0}) or {}
    health_records = list(health_data_col.find({"user_id": user_id}, {"_id": 0}))
    return {"user": user, "health_data": health_records}

# ✅ Optional: Endpoint to add raw health data
@app.post("/health-data")
def add_health_data(data: HealthData):
    doc = data.dict()
    doc["timestamp"] = datetime.now().isoformat()

    try:
        health_data_col.insert_one(doc)
    except Exception as e:
        print(f"⚠ DB Insert Skipped: {e}")

    return {"message": "Health data recorded successfully", "data": doc}