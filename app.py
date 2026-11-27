
import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load('student_model.pkl')

# App title
st.title("Student Marks Prediction App")

st.write("Enter your study hours to predict your marks.")

# Input slider
hours = st.slider("Select Study Hours", 1, 10, 5)

# Prediction button
if st.button("Predict Marks"):
    prediction = model.predict(pd.DataFrame({'Hours': [hours]}))

    st.success(f"Predicted Marks: {prediction[0]:.2f}")
