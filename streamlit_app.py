
import streamlit as st
import pandas as pd
import joblib
import os

# --------------------------------
# 1. Configure Streamlit Page
# --------------------------------

st.set_page_config(
    page_title="California House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# --------------------------------
# 2. Load Model and Scaler
# --------------------------------

@st.cache_resource
def load_model():
    model = joblib.load("house_price_model.pkl")
    scaler = joblib.load("house_price_scaler.pkl")
    return model, scaler

try:
    model, scaler = load_model()

except FileNotFoundError:
    st.error(
        "Model or scaler file not found. "
        "Please upload house_price_model.pkl and "
        "house_price_scaler.pkl to your GitHub repository."
    )
    st.stop()

except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# --------------------------------
# 3. Application Title
# --------------------------------

st.title("🏠 California House Price Prediction")

st.write(
    "Welcome! Enter the housing information below "
    "to estimate the median house value in California."
)

st.info(
    "This application uses a trained Linear Regression "
    "Machine Learning model."
)

# --------------------------------
# 4. Collect Housing Information
# --------------------------------

st.subheader("Enter House Details")

col1, col2 = st.columns(2)

with col1:

    medinc = st.number_input(
        "Median Income",
        min_value=0.0,
        value=5.0,
        step=0.1
    )

    houseage = st.number_input(
        "House Age",
        min_value=0.0,
        max_value=52.0,
        value=25.0,
        step=1.0
    )

    averooms = st.number_input(
        "Average Rooms",
        min_value=0.0,
        value=6.0,
        step=0.1
    )

    avebedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.0,
        value=1.2,
        step=0.1
    )

with col2:

    population = st.number_input(
        "Population",
        min_value=0.0,
        value=1200.0,
        step=10.0
    )

    aveoccup = st.number_input(
        "Average Occupancy",
        min_value=0.0,
        value=3.0,
        step=0.1
    )

    latitude = st.number_input(
        "Latitude",
        min_value=32.54,
        max_value=41.95,
        value=34.05,
        step=0.01
    )

    longitude = st.number_input(
        "Longitude",
        min_value=-124.35,
        max_value=-114.31,
        value=-118.25,
        step=0.01
    )

# --------------------------------
# 5. Prediction Button
# --------------------------------

if st.button("Predict House Price", use_container_width=True):

    if averooms <= 0 or avebedrms <= 0 or aveoccup <= 0:
        st.error(
            "Average rooms, bedrooms and occupancy "
            "must be greater than zero."
        )

    else:

        try:

            # Arrange input features in training order
            input_data = pd.DataFrame(
                [[
                    medinc,
                    houseage,
                    averooms,
                    avebedrms,
                    population,
                    aveoccup,
                    latitude,
                    longitude
                ]],
                columns=[
                    "MedInc",
                    "HouseAge",
                    "AveRooms",
                    "AveBedrms",
                    "Population",
                    "AveOccup",
                    "Latitude",
                    "Longitude"
                ]
            )

            # Standardize input features
            input_scaled = scaler.transform(input_data)

            # Predict house value
            prediction = model.predict(input_scaled)

            # Convert dataset units to dollars
            predicted_price = prediction[0] * 100000

            # Display prediction
            st.success("Prediction completed successfully!")

            st.subheader("Predicted House Price")

            st.metric(
                label="Estimated Median House Value",
                value=f"${predicted_price:,.2f}"
            )

            st.caption(
                "This is an estimated median house value "
                "for a California census block group. "
                "It is not a guaranteed selling price "
                "for an individual property."
            )

        except Exception as e:

            st.error(f"Prediction error: {e}")

# --------------------------------
# 6. Application Footer
# --------------------------------

st.divider()

st.caption(
    "California House Price Prediction | "
    "Machine Learning Project using Linear Regression"
)



