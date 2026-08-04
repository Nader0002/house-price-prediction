# House Price Prediction API

An end-to-end Machine Learning project that predicts house prices based on property features. The project includes data analysis, preprocessing, model training, evaluation, deployment with FastAPI, and containerization using Docker.

---

## Project Overview

This project predicts house prices using supervised machine learning techniques.

The workflow includes:

- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Model training
- Model evaluation
- Model persistence with Joblib
- REST API using FastAPI
- Docker containerization

---

## Project Structure

```
house-price-prediction/
│
├── api/
│   ├── main.py          # FastAPI application
│   ├── model.py         # Load trained model
│   ├── schemas.py       # Request validation
│   └── database.py
│
├── data/
│   └── raw/
│
├── models/
│   └── house_price_model.pkl
│
├── notebooks/
│   └── 01_eda.ipynb
│
├── sql/
├── src/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Dataset

The dataset contains information about residential properties, including:

- Area
- Bedrooms
- Bathrooms
- Stories
- Main road access
- Guest room
- Basement
- Hot water heating
- Air conditioning
- Parking
- Preferred area
- Furnishing status

Target variable:

- House Price

---

## Exploratory Data Analysis

The project includes:

- Dataset inspection
- Missing value analysis
- Duplicate detection
- Summary statistics
- Price distribution
- Correlation analysis
- Correlation heatmap
- Boxplots
- Scatter plots

---

## Machine Learning Models

The following regression algorithms were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

The final deployed model is:

**Linear Regression**

---

## Model Evaluation

Evaluation metrics used:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

---

## FastAPI

The trained model is deployed using FastAPI.

Available endpoint:

```
POST /predict
```

Example request:

```json
{
  "area": 7000,
  "bedrooms": 3,
  "bathrooms": 2,
  "stories": 2,
  "mainroad": "yes",
  "guestroom": "no",
  "basement": "yes",
  "hotwaterheating": "no",
  "airconditioning": "yes",
  "parking": 2,
  "prefarea": "yes",
  "furnishingstatus": "furnished"
}
```

Example response:

```json
{
  "predicted_price": 7775165.11,
  "currency": "INR",
  "model": "Linear Regression",
  "status": "success"
}
```
![alt text](<Swagger UI-1.jpg>)
---

## Docker

Build the image:

```bash
docker compose build
```

Run the container:

```bash
docker compose up
```

Swagger UI:

```
http://localhost:8000/docs
```
![FastAPI](<Swagger UI.jpg>)
---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib
- FastAPI
- Pydantic
- Docker
- Docker Compose
- Matplotlib
- Seaborn

---

## Learning Outcomes

Through this project I applied my knowledge in:

- Data preprocessing
- Feature engineering
- Regression algorithms
- Pipeline creation
- Model comparison
- Model serialization
- REST API development
- Docker containerization
- Machine Learning deployment


## Correlation Heatmap

![Correlation heatmap](<Correlation heatmap.png>)

## Docker container 

![Docker container](<Docker desktop with container.jpg>)

## Histogram 

![Histogram](Histogram.png)