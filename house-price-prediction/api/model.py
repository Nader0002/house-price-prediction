# Import joblib to load the trained model
import joblib


# Load the trained machine learning pipeline
model = joblib.load("models/house_price_model.pkl")


# Predict the house price
def predict_house_price(data):
    prediction = model.predict(data)

    return float(prediction[0])