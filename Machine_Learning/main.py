from fastapi import  FastAPI
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from pydantic import BaseModel
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

df=pd.read_csv("dataset/housing.csv")
x=df[["size","bedrooms","age"]]
y=df["price"]
model = LinearRegression()
model.fit(x,y)
class HouseInput(BaseModel):
    size: int
    bedrooms: int
    age: int

@app.post("/predict")
def predict(input: HouseInput):
    features = np.array([[input.size, input.bedrooms, input.age, input.price]])
    price=model.predict(features)
    return {
        "predicted_price":int(price[0])
    }