import quandl , math
import pandas as pd
from sklearn import preprocessing , svm
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np
from datetime import datetime


#df=quandl.get("BSE/BOM500470")
df=pd.read_csv('data.csv')

df=df.loc[2788:]
#print(df)
data=pd.DataFrame()
data=df[['WAP' , 'Spread H-L' , 'Spread C-O' , 'Close']]
 
label_variable='Close'

forecast_count=int(math.ceil(0.01*len(df)))
data['Label']=df[label_variable].shift(-forecast_count)
data.dropna(inplace=True)
#print(data)

X=np.array(data.drop('Label' , axis=1))
Y=np.array(data['Label'])

X=preprocessing.scale(X)

X_train , X_test , Y_train , Y_test = train_test_split(X,Y , test_size=0.2)

model=LinearRegression(n_jobs=-1)
model.fit(X_train , Y_train)
acc=model.score(X_test , Y_test)
print(acc)