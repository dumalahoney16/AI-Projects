from pymongo import MongoClient
from datetime import datetime

def convert_forecast_for_mongo(forecast_list):
    return [
        {
            "ds":item['ds'].to_pydatetime() if hasattr(item['ds'], 'to_pydatetime') else item['ds'],
            "yhat":float(item['yhat']),
            "yhat_lower":float(item['yhat_lower']),
            "yhat_upper":float(item['yhat_upper']),
        }
        for item in forecast_list   
    ]
#mongo db connection server url database collection
MONGO_URL = "mongodb://localhost:27017/"
MONGO_DB = "forecast_db"
MONGO_COLLECTION = "forecasts"
def save_forecast_to_mongo(forecast, store_id, dept_id):
    client = MongoClient(MONGO_URL)
    db = client[MONGO_DB]
    collection = db[MONGO_COLLECTION]

    forecast_data = convert_forecast_for_mongo(forecast)

    for item in forecast_data:
        item['store_id'] = store_id
        item['dept_id'] = dept_id
        item['created_at'] = datetime.now()

    collection.insert_many(forecast_data)
    client.close()
