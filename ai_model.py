
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Demo training dataset
data = pd.DataFrame({
    "temperature": [
        25, 28, 30, 35, 40, 45, 50,
        27, 32, 38, 42, 48, 55, 60
    ],
    "humidity": [
        40, 45, 50, 55, 60, 70, 80,
        35, 50, 65, 75, 85, 90, 95
    ],
    "gas": [
        10, 15, 20, 30, 45, 60, 80,
        12, 25, 40, 55, 70, 85, 95
    ],
    "obstacle": [
        100, 90, 80, 70, 60, 40, 10,
        120, 80, 60, 35, 20, 15, 5
    ],
    "risk": [
        "Low", "Low", "Low", "Medium",
        "Medium", "High", "High",
        "Low", "Low", "Medium", "Medium",
        "High", "High", "High"
    ]
})

X = data.drop("risk", axis=1)
y = data["risk"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


def predict_risk(temperature, humidity, gas, obstacle):

    input_data = pd.DataFrame([{
        "temperature": temperature,
        "humidity": humidity,
        "gas": gas,
        "obstacle": obstacle
    }])

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    return prediction, round(confidence, 2)
