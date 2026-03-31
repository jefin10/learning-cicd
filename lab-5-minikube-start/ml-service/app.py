from fastapi import FastAPI
from pydantic import BaseModel
import random

# Initialize FastAPI application
app = FastAPI(title="ML-as-a-Service on Minikube")

# Define the request data format
class PredictionInput(BaseModel):
    data: list[float]

# The prediction endpoint
@app.post("/predict")
async def predict(input_data: PredictionInput):
    # Simulating a model prediction by generating a random classification (0, 1, or 2)
    prediction = random.randint(0, 2)
    
    # Class names for Iris dataset (for illustration)
    class_names = ["setosa", "versicolor", "virginica"]
    
    return {
        "status": "success",
        "input_received": input_data.data,
        "prediction": prediction,
        "class_name": class_names[prediction]
    }

@app.get("/")
def home():
    return {"message": "Welcome to the Random ML-as-a-Service!"}
