import pandas as pd
import streamlit as st

# Read the CSV with your friend's ML predictions
df = pd.read_csv("silo_data.csv")

st.title("📊 Smart Silo Monitoring Dashboard")
st.subheader("Sensor & ML Predictions")

# Display full table
st.dataframe(df)

# Show alerts for stock recommendation
latest_stock = df.iloc[-1]  # last row
if "Clear" in latest_stock["Stock_Recommendation"]:
    st.warning(f"⚠️ {latest_stock['Stock_Recommendation']}")
else:
    st.success(f"✅ {latest_stock['Stock_Recommendation']}")
