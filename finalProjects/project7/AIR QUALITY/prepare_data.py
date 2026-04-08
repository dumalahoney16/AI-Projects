from dbm import error
import pandas as pd

def load_and_merge_data():
    sales_df = pd.read_csv("AirQualityUCI.csv", sep=";",decimal=",",encoding="latin1")
    df=sales_df.iloc[:,:-2]

    df["Time"]=df["Time"].str.replace(".",",",regex=True)

    df["DateTime"]=pd.to_datetime(df["Date"] +" "+df["Time"],dayfirst=True,errors='coerce')
    df=df.rename(columns={"CO(GT)":"CO_concentration",})
    df.replace(-200, pd.NA, inplace=True)
    df=df["DateTime","CO_concentration"].dropna()
    df=df.ffill().bfill()

    return df