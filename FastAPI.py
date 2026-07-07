from fastapi import FastAPI 
from pydantic import BaseModel
import joblib

app = FastAPI()

model = joblib.load("loan_model.joblib")

class LoanRequest(BaseModel):  # data is coming in JSON and converted to this model
    age : int 
    salary : float 
    
@app.get("/")
def home():
    return {
        "message": "Loan Prediction API is Running"
    }

@app.post("/predict")
def predict(request:LoanRequest):
    input_data=[[request.age, request.salary]]
    prediction = model.predict(input_data)
    if prediction[0] == 1:
        result = "Loan Approved"
    else:
        result = "Loan Rejected"

    return {"prediction": result}
