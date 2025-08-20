import streamlit as st
import requests

st.title("ML Prediction App")

input_data = st.text_input("Enter some data:")

if st.button("Predict"):
    response = requests.post("http://<23.21.85.1>:8000/predict", json={"data": input_data})
    if response.status_code == 200:
        st.write("Prediction:", response.json())
    else:
        st.write("Error:", response.text)
