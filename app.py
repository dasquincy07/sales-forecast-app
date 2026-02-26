import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.title("📊 Sales Forecasting App")

st.write("Predict monthly sales based on historical patterns")

# Example user input
month = st.slider("Select Month (1–12)", 1, 12, key="month_slider")

# Dummy model (replace later with your real trained model)
def simple_model(m):
    return 200 + (m * 15)

prediction = simple_model(month)

st.subheader("Predicted Sales:")
st.write(f"${prediction}")
import streamlit as st
import pandas as pd
import numpy as np

st.title("📊 Sales Forecasting App")

st.write("Predict monthly sales based on historical patterns")

month = st.slider("Select Month (1–12)", 1, 12)

def simple_model(m):
    return 200 + (m * 15)

prediction = simple_model(month)

st.subheader("Predicted Sales:")
st.write(f"${prediction}")

