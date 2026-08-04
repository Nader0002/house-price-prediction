# Import FastAPI framework
from fastapi import FastAPI

# Import pandas for creating DataFrames
import pandas as pd

# Import the input schema
from api.schemas import HouseData

# Import the prediction function
from api.model import predict_house_price


# Create the FastAPI application
app = FastAPI()


# Create the prediction endpoint
@app.post("/predict")
def predict(data: HouseData):

    # Convert the received data into a dictionary
    house = data.model_dump()

    # Convert the dictionary into a DataFrame
    house_df = pd.DataFrame([house])

    # Predict the house price
    predicted_price = predict_house_price(house_df)

    # Return the prediction response
    return {
    "predicted_price": round(predicted_price, 2),
    "currency": "INR",
    "model": "Linear Regression",
    "status": "success"
}

