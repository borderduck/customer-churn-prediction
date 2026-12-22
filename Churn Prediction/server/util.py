
import pickle
import json
import numpy as np
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the trained XGBoost model
model_path = os.path.join(BASE_DIR, "artifacts", "churn_model.pkl")
with open(model_path, "rb") as f:
    model = pickle.load(f)

# Load the feature columns
columns_path = os.path.join(BASE_DIR, "artifacts", "columns.json")

#Load the columns
with open(columns_path, "r") as f:
    columns = json.load(f)

data_columns = columns["data_columns"]

#Load the thresholds
thresholds_path = os.path.join(BASE_DIR, "artifacts", "thresholds.json")
with open(thresholds_path, "r") as f:
    thresholds = json.load(f)
expensive_threshold = thresholds["expensive_threshold"]
cheap_threshold = thresholds["cheap_threshold"]

def predict_churn(customer_data):
    input_df = preprocess_customer(customer_data)

    # Predict churn probability
    churn_probability = model.predict_proba(input_df)[0, 1]

    # Decide campaign automatically
    if churn_probability >= expensive_threshold:
        campaign = "Costly Retention Programme"
    elif churn_probability >= cheap_threshold:
        campaign = "Cheap Retention Programme"
    else:
        campaign = "No Retention Programme"

    return {
        "churn_probability": float(churn_probability),
        "campaign": campaign}

def preprocess_customer(customer_data):

    # Convert customer input into a DataFrame
    df = pd.DataFrame([customer_data])

    # Remove customerID if present
    df.drop(columns=['customerID'], errors='ignore', inplace=True)

    # Gender encoding
    df['genderMale'] = (df['gender'] == 'Male').astype(int)
    df.drop(columns=['gender'], inplace=True)

    # Yes/No encoding
    binary_columns = [
        'Partner',
        'Dependents',
        'PhoneService',
        'MultipleLines',
        'OnlineSecurity',
        'OnlineBackup',
        'DeviceProtection',
        'TechSupport',
        'StreamingTV',
        'StreamingMovies',
        'PaperlessBilling'
    ]

    for col in binary_columns:
        df[col] = (df[col] == 'Yes').astype(int)

    # One-hot encoding
    df = pd.get_dummies(
        df,
        prefix='internetservice',
        columns=['InternetService'],
        dtype=int
    )

    df = pd.get_dummies(
        df,
        prefix='contract',
        columns=['Contract'],
        dtype=int
    )

    df = pd.get_dummies(
        df,
        prefix='paymentmethod',
        columns=['PaymentMethod'],
        dtype=int
    )

    # Ensure exactly the model's 26 features, in the correct order
    model_columns = model.feature_names_in_.tolist()
    df = df.reindex(columns=model_columns, fill_value=0)
    return df
