

import streamlit as st
import pandas as pd
import numpy as np
import joblib

print("librabries imported successfully")

# Configure the application
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load trained model and scaler
model = joblib.load("house_price_model.pkl")
scaler = joblib.load("house_price_scaler.pkl")

# Application title
st.title("🏠 House Price Prediction App")

st.write(
    "Enter the housing information below "
    "to predict the median house value."
)

st.info("This application uses a trained Linear Regression model.")

# Collect user inputs
st.subheader("Enter House Details")

col1, col2 = st.columns(2)

with col1:
    medinc = st.number_input(
        "Median Income",
        min_value=0.0,
        value=5.0
    )

    houseage = st.number_input(
        "House Age",
        min_value=0.0,
        value=25.0
    )

    averooms = st.number_input(
        "Average Rooms",
        min_value=0.0,
        value=6.0
    )

    avebedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.0,
        value=1.2
    )

with col2:
    population = st.number_input(
        "Population",
        min_value=0.0,
        value=1200.0
    )

    aveoccup = st.number_input(
        "Average Occupancy",
        min_value=0.0,
        value=3.0
    )

    latitude = st.number_input(
        "Latitude",
        min_value=-90.0,
        max_value=90.0,
        value=34.05
    )

    longitude = st.number_input(
        "Longitude",
        min_value=-180.0,
        max_value=180.0,
        value=-118.25
    )

# Prediction button
if st.button("Predict House Price"):

    # Arrange inputs in the same order used during training
    input_data = pd.DataFrame([{
        "MedInc": medinc,
        "HouseAge": houseage,
        "AveRooms": averooms,
        "AveBedrms": avebedrms,
        "Population": population,
        "AveOccup": aveoccup,
        "Latitude": latitude,
        "Longitude": longitude
    }])

    # Scale user input
    input_scaled = scaler.transform(input_data)

    # Make prediction
    prediction = model.predict(input_scaled)

    # Convert prediction to dollars
    predicted_price = prediction[0] * 100000

    # Display result
    st.success("Prediction completed!")

    st.subheader("Predicted House Price")

    st.metric(
        label="Estimated Median House Value",
        value=f"${predicted_price:,.2f}"
    )

    st.caption(
        "This is an estimate from the machine learning model, "
        "not a guaranteed market valuation."
    )


