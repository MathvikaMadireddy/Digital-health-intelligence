import streamlit as st
import pandas as pd
import requests
from pymongo import MongoClient
import os

FASTAPI_URL = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB", "digital_health")

st.set_page_config(page_title="Digital Health Intelligence", layout="wide")
st.title("🏥 Digital Health Intelligence Dashboard (Windows)")

# Sidebar - connection info
st.sidebar.header("Connection")
st.sidebar.write("FastAPI URL:")
api_url = st.sidebar.text_input("API URL", FASTAPI_URL)
st.sidebar.write("MongoDB URI:")
mongo_uri = st.sidebar.text_input("MongoDB URI", MONGO_URI)

# Tabs
tab1, tab2, tab3 = st.tabs(["User Data", "Predictions", "Analysis"])

# Connect to Mongo if possible
client = None
db = None
try:
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
    db = client[DB_NAME]
except Exception as e:
    st.warning("Could not connect to MongoDB. Analysis will be limited. Error: " + str(e))

with tab1:
    st.subheader("👤 User Profiles (sample)")
    if db is not None:
        users = list(db["users"].find({}, {"_id": 0}))
        if users:
            st.dataframe(pd.DataFrame(users))
        else:
            st.info("No users found. Run sample_data/insert_sample_data.py to add demo data.")
    else:
        st.info("MongoDB not connected.")

with tab2:
    st.subheader("🔮 Make a Prediction")
    user_id = st.text_input("User ID", "user123")
    heart_rate = st.number_input("Heart Rate", 0, 200, 78)
    blood_sugar = st.number_input("Blood Sugar", 0.0, 500.0, 95.0)
    oxygen_saturation = st.number_input("Oxygen Saturation", 0, 100, 98)
    temperature = st.number_input("Temperature (°C)", 30.0, 45.0, 36.8)

    if st.button("Predict"):
        payload = {
            "user_id": user_id,
            "heart_rate": int(heart_rate),
            "blood_sugar": float(blood_sugar),
            "oxygen_saturation": int(oxygen_saturation),
            "temperature": float(temperature)
        }
        try:
            r = requests.post(f"{api_url}/predict", json=payload, timeout=5)
            if r.status_code == 200:
                res = r.json()
                st.success(f"Prediction: {res['prediction']} ({res['confidence_score']:.2f})")
            else:
                st.error(f"API Error: {r.status_code} - {r.text}")
        except Exception as e:
            st.error(f"Could not reach API: {e}")

with tab3:
    st.subheader("📈 Analysis & Trends")
    if db is not None:
        preds = list(db["predictions"].find({}, {"_id": 0}))
        if preds:
            dfp = pd.DataFrame(preds)
            st.write("Recent predictions:")
            st.dataframe(dfp.tail(20))
            st.write("Prediction counts:")
            st.bar_chart(dfp["prediction"].value_counts())
            st.write("Probability / Confidence distribution:")
            if "confidence_score" in dfp.columns:
                st.bar_chart(dfp["confidence_score"])
            if "timestamp" in dfp.columns:
                try:
                    dfp["timestamp"] = pd.to_datetime(dfp["timestamp"])
                    st.line_chart(
                        dfp.set_index("timestamp")["confidence_score"].rolling(3).mean()
                    )
                except Exception:
                    pass
        else:
            st.info("No prediction logs yet.")
    else:
        st.info("MongoDB not connected - cannot show analysis.")