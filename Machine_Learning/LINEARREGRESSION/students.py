# Scikit-learn is a free Python library for traditional machine learning.
# It has ready-made tools for preparing data, training models and checking results.
# You install it as scikit-learn but import it as
# pip install scikit-learn
#LinearRegression internally built y=mx+c

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#LinearRegression requires 2d shape , to reshape 1d arrary to 2d arrary we need to call reshape() method
#here -1 means take the element and from 1d arrary and eliminate it
#y=mX+c , here X should be in 2d , y is 1d , hence we are converting 1d to 2d array
X = np.array([1,2,3,4,5]).reshape(-1,1)
# [[1],[2],[3],[4],[5]]

#if student studied 1,2,3,4 and 5 hrs the marks he secure 20.40.60,80 and 100
y = np.array([20,40,60,80,100])

#create object to LinearRegression class
model = LinearRegression()

#for model we need to provide data i.e. X and Y data to train the model
model.fit(X,y)

#we need to test
marks = model.predict([[10]])
print(marks[0])


