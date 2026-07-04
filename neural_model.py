import tensorflow as tf
from keras import Sequential
from keras.layers import Dense
from keras.losses import mean_squared_error
import pandas as pd 
import numpy as np
from datetime import datetime
from sklearn.model_selection import train_test_split

date_format = "%Y-%m-%d %H:%M:%S"

data = pd.read_csv("App2\main.csv")


first_date = datetime.strptime(data['date'][0] , date_format)

date=[]
for i in range(len(data)):
    x = datetime.strptime(data['date'][i] , date_format)
    data["date"][i] = ((abs(x-first_date).seconds)/60)*100


X = data.iloc[1: ,:4]
Y = data.iloc[1: , 4]

X = X.to_numpy()
Y = Y.to_numpy()
X = np.asarray(X).astype(np.float32)
Y = np.asarray(Y).astype(np.float32)

x_train , x_test , y_train ,y_test =train_test_split(X , Y , test_size=0.3 , random_state=42)

X_train_size = len(x_train)
y_train_size = len(y_train)



model = Sequential([
    Dense(100 ,activation = "relu"),
    Dense(75 , activation = 'relu'),
    Dense(50 , activation = "relu"),
    Dense(25 , activation = "relu"),
    Dense(15 , activation = "relu"),
    Dense(5  , activation = "relu"),
    Dense(1  , activation = "linear"),
])

model.compile(loss=mean_squared_error)
model.fit(x_train, y_train , epochs=50, validation_data=(x_test , y_test))
