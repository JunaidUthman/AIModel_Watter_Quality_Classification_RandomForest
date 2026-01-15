from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import os

app = FastAPI(title="Water Quality API")

class PredictionRequest(BaseModel):
    ph: float
    temperature: float
    turbidity: float

class PredictionResponse(BaseModel):
    status: str
    prediction_value: int
    data: PredictionRequest

model = None

@app.on_event("startup")
def load_model():
    global model
    model_path = "water_quality_model.pkl"
    if not os.path.exists(model_path):
        print(f"Error: Model file '{model_path}' not found.")
        return
    model = joblib.load(model_path)
    print(f"Model loaded correctly from {model_path}")

@app.get("/")
def read_root():
    return {"message": "Water Quality Classification API is running", "model_loaded": model is not None}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    # Use column names matching training: 'ph', 'temperature', 'turbidite'
    input_data = pd.DataFrame([[request.ph, request.temperature, request.turbidity]], 
                             columns=['ph', 'temperature', 'turbidite'])
    
    prediction = int(model.predict(input_data)[0])
    status = "SAINE" if prediction == 1 else "POLLUÉE"
    
    return PredictionResponse(
        status=status,
        prediction_value=prediction,
        data=request
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
