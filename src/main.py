from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import os
import sys

# Add src to path if needed to import config
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    import config
except ImportError:
    # If main.py is in src, config should be importable directly
    import config

app = FastAPI(title="Water Quality API")

# Path to the model file (relative to the project root)
# config.MODEL_FILE is "water_quality_model.pkl"
# If we run from project root, it should be findable.
# If config.MODEL_FILE is just a filename, we might need to adjust path if running from src.

class PredictionRequest(BaseModel):
    ph: float
    temp: float
    turb: float

class PredictionResponse(BaseModel):
    status: str
    prediction_value: int
    data: PredictionRequest

model = None

@app.on_event("startup")
def load_model():
    global model
    model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), config.MODEL_FILE)
    if not os.path.exists(model_path):
        # Try current directory too just in case
        model_path = config.MODEL_FILE
        if not os.path.exists(model_path):
            print(f"Error: Model file '{config.MODEL_FILE}' not found.")
            # We don't exit(1) here to allow the app to start but predict will fail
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
    
    # Format data for the model
    # The model expects columns: ['ph', 'temperature', 'turbidite']
    input_data = pd.DataFrame([[request.ph, request.temp, request.turb]], 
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
    uvicorn.run(app, host="0.0.0.0", port=8000)
