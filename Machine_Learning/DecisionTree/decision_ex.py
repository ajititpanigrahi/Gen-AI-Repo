#usnig pydantic library import skeleton
from pydantic import BaseModel
# deals - tabular data
import pandas as pd

# from scikit-learn it provide all the algorithm libraries for Regression and classification
from sklearn.tree import DecisionTreeClassifier

# import root algo
from sklearn import tree

# draw graphs with the help of matplotlib
import matplotlib.pyplot as plt

from fastapi import FastAPI

#here Weather and Temperatures are feature input data , play is called Label output data
# data1 = {
#     "Weather": [0,1,2,0,1,2],
#     "Temperatures":[30,25,20,28,22,24],
#     "Play": [0,1,1,0,1,1]
# }
# df = pd.DataFrame(data1)
# x = df[["Weather","Temperatures"]]
# y = df["Play"]
# print(df)
# print(y)

data = pd.read_excel("Decision.xlsx")
df = pd.DataFrame(data)
# print(df)
x = df[["Weather","Temperatures"]] #input data we need to take 2D arrary is known as Feature
y = df["Play"] #output data is known as Label
# print(y)

#creating object to model,initializing the model, it is predefined model
model = DecisionTreeClassifier()
model.fit(x,y) #to train the model using input and output data

# res = model.predict([[2,20]]) #predict the result if Weather  is Sunny and Temperature is 20 input is hardcoded here
# print(res[0])
plt.scatter(df["Weather"],df["Play"],color="green")
plt.show()

#to define BaseModel,Schema is defined
class Game(BaseModel):
    Weather:int
    Temp:int

#initialize the FastAPI
app = FastAPI()
#to create post method,post request
@app.post("/game")
#create a function using def keyword ,data coming from swagger
def game(input:Game):
    res = model.predict([[input.Weather,input.Temp]]) #predict the result using predict method of model

    #giving result to back
    return {
        "decision" : int(res[0])
    }

# to run this FastAPI use this command - uvicorn decision_ex:app --reload
# use this  http://127.0.0.1:8000/docs as swagger api to test all the senarios