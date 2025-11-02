# backend/train_model.py

import tensorflow as tf
import numpy as np

# ----------------------------
# Step 1: Train the model
# ----------------------------

# Features: heart_rate, blood_sugar, oxygen_saturation, temperature
X = np.random.rand(1000, 4) * [40, 150, 10, 6] + [60, 80, 90, 35]
y = ((X[:, 0] > 100) | (X[:, 1] > 160)).astype(int)  # Simple rule for "High Risk"

# Build a simple neural network
model = tf.keras.Sequential([
    tf.keras.layers.Dense(8, activation='relu', input_shape=(4,)),
    tf.keras.layers.Dense(4, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X, y, epochs=20, batch_size=16, verbose=1)

# Save the trained model
model.save("backend/health_model.h5")
print("✅ Model saved to backend/health_model.h5")

# ----------------------------
# Step 2: Prediction function
# ----------------------------

def predict_health(input_data):
    """
    Predicts health risk based on input features.
    
    Parameters:
        input_data: list or array with 4 values
                    [heart_rate, blood_sugar, oxygen_saturation, temperature]
                    
    Returns:
        int: 0 (Low Risk) or 1 (High Risk)
    """
    loaded_model = tf.keras.models.load_model("backend/health_model.h5")
    input_array = np.array(input_data).reshape(1, -1)
    prediction = loaded_model.predict(input_array)
    return int(prediction[0][0] > 0.5)