from forecast_model import train_prophet_model

forecast = train_prophet_model(store_id=1, dept_id=1)
print(forecast)