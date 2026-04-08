from prophet import Prophet
from prepare_data import load_and_merge_data

def train_forecast_model():
    # Load and prepare the data
    df = load_and_merge_data()
    
    # Rename columns for Prophet
    df = df.rename(columns={"DateTime": "ds", "CO_concentration": "y"})
    
    # Initialize the Prophet model
    model = Prophet()
    
    # Fit the model to the data
    model.fit(df)
    
    return model