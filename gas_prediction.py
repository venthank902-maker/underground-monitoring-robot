
from sklearn.linear_model import LinearRegression


def predict_gas_trend(gas_history):

    # Check minimum readings
    if len(gas_history) < 3:
        raise ValueError("At least 3 gas readings are required.")

    # Prepare training data
    X = [[i] for i in range(len(gas_history))]
    y = gas_history

    # Train Linear Regression model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next gas reading
    next_index = [[len(gas_history)]]
    predicted_gas = model.predict(next_index)[0]

    # Detect trend
    if model.coef_[0] > 0.5:
        trend = "Increasing"
    elif model.coef_[0] < -0.5:
        trend = "Decreasing"
    else:
        trend = "Stable"

    predicted_gas = max(0, min(100, predicted_gas))

    return round(predicted_gas, 2), trend

