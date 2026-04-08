import streamlit as st
import pandas as pd
import joblib
import datetime

st.set_page_config(page_title="Energy Predictor", page_icon="⚡")
st.title("⚡ Energy Consumption Predictor")

model = joblib.load("model.pkl")

model_columns = [
    'num_occupants',
    'house_size_sqft',
    'monthly_income',
    'outside_temp_celsius',
    'year',
    'month',
    'day',
    'season',
    'heating_type_Electric',
    'heating_type_Gas',
    'heating_type_None',
    'cooling_type_ac',
    'cooling_type_fan',
    'cooling_type_none',
    'manual_override_Yes',
    'manual_override_No',
    'is_weekend',
    'temp_above_avg',
    'income_per_person',
    'square_feet_per_person',
    'high_income_flag',
    'low_temp_flag',
    'season_spring',
    'season_summer',
    'season_fall',
    'season_winter',
    'day_of_week_0',
    'day_of_week_6',
    'energy_star_home'
]

with st.form("user_inputs"):
    st.header("📝 Enter Input Data")

    col1, col2 = st.columns(2)
    with col1:
        num_occupants = st.number_input("Occupants", min_value=1, value=3)
        house_size = st.number_input("House Size (sqft)", min_value=100, value=1500)
        income = st.number_input("Monthly Income", min_value=1000, value=40000)
        temp = st.number_input("Outside Temp (°C)", value=22.0)
    with col2:
        date = st.date_input("Date", value=datetime.date.today())
        heating = st.selectbox("Heating Type", ["Electric", "Gas", "None"])
        cooling = st.selectbox("Cooling Type", ["AC", "Fan", "None"])
        manual = st.radio("Manual Override", ["Yes", "No"])
        energy_star = st.checkbox("Energy Star Certified Home")

    submitted = st.form_submit_button("🔮 Predict")

if submitted:
    try:
        day_of_week = date.weekday()
        season_label = {
            12: 'winter', 1: 'winter', 2: 'winter',
            3: 'spring', 4: 'spring', 5: 'spring',
            6: 'summer', 7: 'summer', 8: 'summer'
        }.get(date.month, 'fall')

        features = {
            'num_occupants': num_occupants,
            'house_size_sqft': house_size,
            'monthly_income': income,
            'outside_temp_celsius': temp,
            'year': date.year,
            'month': date.month,
            'day': date.day,
            'season': season_label,
            f'heating_type_{heating}': 1,
            f'cooling_type_{cooling}': 1,
            f'manual_override_{manual}': 1,
            'is_weekend': 1 if day_of_week >= 5 else 0,
            'temp_above_avg': 1 if temp > 20 else 0,  # Example threshold
            'income_per_person': income / num_occupants,
            'square_feet_per_person': house_size / num_occupants,
            'high_income_flag': 1 if income > 50000 else 0,  # Example threshold
            'low_temp_flag': 1 if temp < 15 else 0,  # Example threshold
            f'season_{season_label}': 1,
            f'day_of_week_{day_of_week}': 1,
            'energy_star_home': int(energy_star)
        }
        df= pd.DataFrame([{col: features.get(col, 0) for col in model_columns}])
        prediction = model.predict(df)[0]
        st.success(f"Predicted Energy Consumption: {prediction:.2f} kWh")
    except Exception as e:
        st.error(f"Error in prediction: {str(e)}")

