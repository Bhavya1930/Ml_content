from fastapi import FASTAPI
from pydantic import BaseModel
import joblib
import numpy as np

ml=joblib.load("C:\\Users\\bhavy\\OneDrive\\Desktop\\Iris.csv")

spec_cls=["setosa","versicolor","virginca"]

class iris_inp(BaseModel):
    septal_length: float
    septal_width: float
    petal_length: float
    petal_width: float

app=FasTAPI()

@app.get('/')
def read_load():
    return "welcome to the iris flower species prediction"

@app.post('/prd')
def prediction(data:iris_inp):
    fea=np.array([[data.septal_length,data.septal_width,data.petal_length]])
    prd_out=ml.predict(fea)
    return {"predicted_species":int(prd_out[0])}
