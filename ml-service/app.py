from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI()

class InputData(BaseModel):
    x: float

@app.get("/")
def home():
    return {"message": "ML Service Running"}

@app.post("/predict")
def predict(data: InputData):
    y = 2 * data.x + 3
    return {"input": data.x, "prediction": y}
