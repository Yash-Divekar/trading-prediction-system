import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error as mse
from sklearn.metrics import accuracy_score
from alpha_vantage.timeseries import TimeSeries
import matplotlib.pyplot as plt 
from datetime import datetime

#Dynamic Model Used for website
def Prediction(token , test):
    api_key="IDZEYISF5FT9UX3C"

    start_date = "2023-01-01"  
    end_date = "2023-09-29"    

    date_format = "%Y-%m-%d %H:%M:%S"
    
    ts=TimeSeries(key=api_key, output_format="pandas")
    data , meta_data=ts.get_intraday(symbol=f"IBM" ,interval="1day" , outputsize="full")

    data.to_csv("./main.csv")
    data=pd.read_csv("main.csv")

    data.iloc[:,0]=pd.to_datetime(data.iloc[:,0])

    #X=np.array(data.index).reshape(-1,1)
    X=np.column_stack((np.array(data.index).reshape(-1,1),np.array(data["1. open"])))
    Y=data.iloc[:,4]
    date1 = datetime.strptime(str(data["date"][1]), date_format)
    date2 = datetime.strptime(test, date_format)
    x_test = (date2 - date1).total_seconds() / 60
   
    ts = TimeSeries(key=api_key, output_format='pandas')
    data, meta_data = ts.get_quote_endpoint(symbol=f'{token}')
    
    current=float(data["05. price"])
    
    model = LinearRegression()
    model.fit(X, Y)

    pred=float(model.predict([[x_test , current]]))
    
    return pred

  
    
#Static Model used for development
if __name__=="__main__":
    api_key="IDZEYISF5FT9UX3C"

    start_date = "2023-01-01"  
    end_date = "2023-09-29"    

    date_format = "%Y-%m-%d %H:%M:%S"
    
    ts=TimeSeries(key=api_key, output_format="pandas")
    data , meta_data=ts.get_intraday(symbol=f"AMZN" ,interval="1min" , outputsize="full")

    data.to_csv("./main.csv")
    data=pd.read_csv("main.csv")

    data.iloc[:,0]=pd.to_datetime(data.iloc[:,0])

    #X=np.array(data.index).reshape(-1,1)
    X=np.column_stack((np.array(data.index).reshape(-1,1),np.array(data["1. open"])))
    Y=data.iloc[:,4]
    
    X_train , X_test , Y_train , Y_test = train_test_split(X,Y , test_size=0.3)
    model = LinearRegression()
    model.fit(X, Y)

    pred=model.score(X_test,Y_test)
    print(pred)
    