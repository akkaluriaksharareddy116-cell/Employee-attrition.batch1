import streamlit as st
import joblib 
import pandas as pd
import numpy as np
#Load the model and label encoder
model = joblib.load("C:/Users/akkal/OneDrive/Desktop/mrcw/project1/employee_attrition_model.pkl")
label_encoder = joblib.load(" ")
feature_columns = joblib.load("feature_columns.pkl")
st.title("Employee Attrition Prediction")
st.markdown("Enter the employee details to predict whether they are" "likely to leave the company.")
