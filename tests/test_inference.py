from src.serving.inference import predict


CUSTOMER = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "tenure": 5,
    "MonthlyCharges": 95.5,
    "TotalCharges": 477.5,
}


def test_production_model_prediction():
    result = predict(CUSTOMER)

    assert result["prediction"] == "Likely to churn"
    assert result["churn_prediction"] == 1
    assert result["risk_level"] == "Medium"
    assert result["threshold"] == 0.35
    assert abs(result["churn_probability"] - 0.6565) < 0.001
