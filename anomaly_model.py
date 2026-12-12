
import pandas as pd
from sklearn.ensemble import IsolationForest

# Demo training data
training_data = pd.DataFrame({
    "temperature": [
        25, 26, 27, 28, 29, 30, 31,
        32, 28, 27, 29, 30, 31, 26
    ],
    "humidity": [
        40, 42, 45, 48, 50, 52, 55,
        57, 49, 46, 51, 53, 54, 43
    ],
    "gas": [
        10, 12, 15, 18, 20, 22, 25,
        28, 17, 16, 21, 23, 24, 14
    ]
})

# Train AI model
model = IsolationForest(
    contamination=0.10,
    random_state=42
)

model.fit(training_data)


def detect_anomaly(temperature, humidity, gas):

    input_data = pd.DataFrame([{
        "temperature": temperature,
        "humidity": humidity,
        "gas": gas
    }])

    result = model.predict(input_data)[0]

    if result == -1:
        return "Anomaly Detected"

    return "Normal"
