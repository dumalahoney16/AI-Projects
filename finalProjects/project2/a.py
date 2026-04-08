import streamlit as st
import joblib
import pandas as pd

# Load model and training columns
model = joblib.load("model.pkl")
xtrain_columns = joblib.load("xtrain_columns.pkl")

def predict_energy(data):
    df = pd.DataFrame([data])
    
    # Add missing columns and align with training structure
    for col in xtrain_columns:
        if col not in df.columns:
            df[col] = 0
    df = df[xtrain_columns]
    
    prediction = model.predict(df)[0]
    return prediction
def main():
    st.title("🏠 Residential Energy Consumption Predictor")

    sqrt = st.number_input("House Size (sqft)", min_value=100.0, step=50.0)
    income = st.number_input("Monthly Income", min_value=0.0)
    occupants = st.number_input("Number of Occupants", min_value=1)
    temp = st.number_input("Outside Temperature (°C)", value=25.0)

    heating = st.selectbox("Heating Type", ["gas", "electric", "none", "other"])
    cooling = st.selectbox("Cooling Type", ["central", "window", "none", "other"])
    manual = st.selectbox("Manual Override", ["yes", "no", "unknown"])

    day = st.selectbox("Day of Week (0=Mon, 6=Sun)", list(range(7)))
    month = st.selectbox("Month (1-12)", list(range(1, 13)))

    if st.button("Predict Energy Consumption"):
        input_dict = {
            'house_size_sqft': sqrt,
            'monthly_income': income,
            'num_occupants': occupants,
            'outside_temp_celsius': temp,
            'month': month,
            'day_of_week': day,
            f'heating_type_{heating}': 1,
            f'cooling_type_{cooling}': 1,
            f'manual_override_{manual}': 1,
        }

        pred = predict_energy(input_dict)
        st.success(f"Predicted Energy Consumption: {pred:.2f} kWh")

if __name__ == "__main__":
    main()
