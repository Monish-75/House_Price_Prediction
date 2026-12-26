import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")
feature_names = joblib.load("feature_names.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Application title
st.title("🏠 House Price Prediction System")
st.write("Enter house details to predict its estimated price.")

st.divider()

# Input fields
st.subheader("Enter Property Details")

med_inc = st.number_input("Median Income", min_value=0.0, value=3.87)
house_age = st.number_input("House Age", min_value=1.0, value=28.0)
ave_rooms = st.number_input("Average Rooms", min_value=1.0, value=5.0)
ave_bedrms = st.number_input("Average Bedrooms", min_value=0.1, value=1.0)
population = st.number_input("Population", min_value=1.0, value=1000.0)
ave_occup = st.number_input("Average Occupancy", min_value=0.1, value=3.0)
latitude = st.number_input("Latitude", value=34.0)
longitude = st.number_input("Longitude", value=-118.0)

# Prediction
if st.button("Predict House Price", use_container_width=True):

    input_data = pd.DataFrame([{
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }])

    input_data = input_data[feature_names]

    prediction = model.predict(input_data)[0]

    predicted_price = prediction * 100000

    st.success("Prediction Completed!")

    st.metric(
        "Estimated House Price",
        f"${predicted_price:,.2f}"
    )