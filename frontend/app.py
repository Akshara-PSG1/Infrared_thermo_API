import streamlit as st
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000/predict"  # replace with your backend URL on Render when deployed

st.title("🌡️ Infrared Thermography Oral Temperature Prediction")
st.write("Enter the temperature readings below:")

def get_user_input():
    features = {}
    st.write('### Temperature readings from Thermal Image in Degrees Celsius')

    features['T_RC1'] = st.number_input("Enter T_RC1:", value=0.0)
    features['T_RC_Dry1'] = st.number_input("Enter T_RC_Dry1:", value=0.0)
    features['T_RC_Wet1'] = st.number_input("Enter T_RC_Wet1:", value=0.0)
    features['T_RC_Max1'] = st.number_input("Enter T_RC_Max1:", value=0.0)
    features['T_LC1'] = st.number_input("Enter T_LC1:", value=0.0)
    features['T_LC_Dry1'] = st.number_input("Enter T_LC_Dry1:", value=0.0)

    gender = st.selectbox("Select Gender", ("Female", "Male"))
    features['Gender'] = 0 if gender == "Female" else 1

    features['Age'] = st.number_input("Enter Age:", value=0.0)

    ethnicity = st.selectbox("Select Ethnicity", [
        "White", "Black or African-American", "Asian", "Multiracial",
        "Hispanic/Latino", "American Indian or Alaskan Native"])
    e_map = {'White': 0, 'Black or African-American': 1, 'Asian': 2,
             'Multiracial': 3, 'Hispanic/Latino': 4, 'American Indian or Alaskan Native': 5}
    features['Ethnicity'] = e_map[ethnicity]

    features['T_atm'] = st.number_input("Enter T_atm:", value=0.0)
    features['Humidity'] = st.number_input("Enter Humidity:", value=0.0)
    features['Distance'] = st.number_input("Enter Distance:", value=0.0)

    return features

user_input = get_user_input()

if st.button("Predict Oral Temperature"):
    with st.spinner("Predicting..."):
        response = requests.post(API_URL, json=user_input)
        if response.status_code == 200:
            result = response.json()
            if "predicted_temperature" in result:
                st.success(f"Predicted Oral Temperature: {result['predicted_temperature']:.2f} °C")
            else:
                st.error(f"Error: {result.get('error', 'Unknown error')}")
        else:
            st.error("Failed to connect to backend API!")
