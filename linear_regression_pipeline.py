"""
Linear Regression with Pipeline and StandardScaler
Dataset: flood.csv
Purpose: Educational demo + Data Leakage discovery
"""


import pandas as pd 

df =pd.read_csv("flood.CSV")

x = df.drop(["FloodProbability"], axis = 1 ,inplace = False)

y = df["FloodProbability"]

print(df.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.1, random_state=44, shuffle =True)

#Splitted Data


print('X_train shape is ' , X_train.shape)
print('X_test shape is ' , X_test.shape)
print('y_train shape is ' , y_train.shape)
print('y_test shape is ' , y_test.shape)



#Import Libraries
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression



LinearRegressionModel = Pipeline([
    ("scaler",StandardScaler()),
    ("lr", LinearRegression(
        fit_intercept= True,
        copy_X= True,
        n_jobs = -1
    ))
    
    ])



LinearRegressionModel.fit(X_train, y_train)

#Calculating Details




print('Linear Regression Coef is : ',
      LinearRegressionModel.named_steps['lr'].coef_)

print('Linear Regression intercept is : ',
      LinearRegressionModel.named_steps['lr'].intercept_)


print('Linear Regression Train Score is : ' , LinearRegressionModel.score(X_train, y_train))
print('Linear Regression Test Score is : ' , LinearRegressionModel.score(X_test, y_test))

print('----------------------------------------------------')

#Calculating Prediction

y_pred = LinearRegressionModel.predict(X_test)


# print(list(y_pred))

# print(list(y_test))
print('Predicted Value for Linear Regression is : ' , y_pred[:10])