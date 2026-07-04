import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error as mse
from sklearn.metrics import accuracy_score
from alpha_vantage.timeseries import TimeSeries
import matplotlib.pyplot as plt 
from datetime import datetime

"""
def Prediction(token , test , current):
    api_key="IDZEYISF5FT9UX3C"

    start_date = "2023-01-01"  
    end_date = "2023-09-29"    

    date_format = "%Y-%m-%d %H:%M:%S"
    
    ts=TimeSeries(key=api_key, output_format="pandas")
    data , meta_data=ts.get_intraday(symbol=f"{token}" ,interval="1min" , outputsize="full")

    data.to_csv("./main.csv")
    data=pd.read_csv("main.csv")

    data.iloc[:,0]=pd.to_datetime(data.iloc[:,0])

    #X=np.array(data.index).reshape(-1,1)
    X=np.column_stack((np.array(data.index).reshape(-1,1),np.array(data["1. open"])))
    Y=data.iloc[:,4]
    date1 = datetime.strptime(str(data["date"][1]), date_format)
    date2 = datetime.strptime(test, date_format)
    x_test = (date2 - date1).total_seconds() / 60
   
    model = LinearRegression()
    model.fit(X, Y)

    pred=model.predict([[x_test , current]])
   
    return pred

if __name__ == "__main__" :
    print(Prediction("MSFT" , "2024-10-15 12:30:00" , "350.75"))
"""


api_key="IDZEYISF5FT9UX3C"

start_date = "2023-01-01"  
end_date = "2023-09-29"    
token="MSFT"

ts=TimeSeries(key=api_key, output_format="Pandas")
data , meta_data=ts.get_intraday(symbol=token,interval="1min" , outputsize="full")

data.to_csv("./data.csv")

data=pd.read_csv("./data.csv")
data.iloc[:,0]=pd.to_datetime(data.iloc[:,0])

#X=np.column_stack((np.array(data.index).reshape(-1,1),np.array(data.iloc[:,1])))
X=np.array(data.index).reshape(-1,1)
Y=data.iloc[:,4]

x_train , x_test , y_train , y_test = train_test_split(X,Y,random_state=101,test_size=0.3)

model = LinearRegression()
"""print('First Traning....')
model.fit(x_train[0:1000], y_train[0:1000])
print('Second Traning ......')
model.fit(x_train[1000:2000] , y_train[1000:2000])
print('Third Traning ......')
model.fit(x_train[2000:3000] , y_train[2000:3000])
"""
for i in range(10):
    print(f'{i} Traning .....')
    model.fit(x_train[i*1000:(i+1)*1000] , y_train[i*1000:(i+1)*1000])

pred=model.predict(x_test)
#print(pred)
print(f"Mean Squared Error of {token} is {mse(y_test , pred)}")

plt.s