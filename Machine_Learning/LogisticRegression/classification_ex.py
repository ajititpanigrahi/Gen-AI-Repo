import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#LogisticRegression model means yes or no , it is an classification
from sklearn.linear_model import LogisticRegression

data = {
    "hours" : [1,2,3,4,5,6],
    "pass" : [0,0,0,1,1,1]
}

df = pd.DataFrame(data)
# print(df)
X = df[["hours"]]
y = df["pass"]
#
model = LogisticRegression() # sigmoid create object to the LogisticRegression
model.fit(X,y) #Train the model provide X and y values

res = model.predict([[10]]) # test the model
# print(res)
prob = model.predict_proba([[3]]) #predict the probality
# print(prob[0])
#
plt.scatter(df["hours"],df["pass"])
plt.title("Student Graph !!!")
plt.xlabel("Hours")
plt.ylabel("Pass")
plt.show()