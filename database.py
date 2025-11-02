from pymongo import MongoClient
import os
# 🔹 MongoDB Connection (update with your credentials if needed)
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "digital_health"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# 🔹 Collections
users_col = db["users"]            # Stores user profiles
health_data_col = db["health_data"] # Stores raw health readings
predictions_col = db["predictions"] # Stores ML model predictions

# ✅ Test connection
try:
    print("✅ Connected to MongoDB:", client.server_info()["version"])
except Exception as e:
    print("❌ MongoDB connection failed:", e)