import streamlit as st
from forecast_model import train_prophet_model
from mongo_utils import save_forecast_to_mongo
from prepare_data import load_and_merge_data
import pandas as pd
import datetime
from prophet import Prophet

st.set_page_config(page_title="Sales Forecasting App", layout="wide")
st.title("Sales Forecasting App")
store_id = st.number_input("Enter Store ID", min_value=1, value=1)
dept_id = st.number_input("Enter Department ID", min_value=1, value=1)
periods = st.number_input("Enter Forecast Periods", min_value=1, value=90)

if st.button("Run Forecast"):
    df = load_and_merge_data()
    df_filtered = df[(df["Store"] == store_id) & (df["Dept"] == dept_id)]
    
    if df_filtered.empty:
        st.error("No data found for the selected Store ID and Department ID.")
    else:
        forecast = train_prophet_model(store_id=store_id, dept_id=dept_id, periods=periods)
        st.write("Forecast Data:")
        st.dataframe(forecast)
        #st.plotly_chart(forecast.set_index('ds')[['yhat', 'yhat_lower', 'yhat_upper']])
        save_forecast_to_mongo(forecast.to_dict('records'), store_id, dept_id)
        st.success("Forecast saved to MongoDB successfully!")