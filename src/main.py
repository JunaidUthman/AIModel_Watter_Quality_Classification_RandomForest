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
    import config

app = FastAPI(title="Water Quality API")

# --- MODIFICATION ICI : On utilise les noms complets ---
class PredictionRequest(BaseModel):
    ph: float
    temperature: float  # Au lieu de 'temp'
    turbidity: float    # Au lieu de 'turb'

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
        model_path = config.MODEL_FILE
        if not os.path.exists(model_path):
            print(f"Error: Model file '{config.MODEL_FILE}' not found.")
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
    
    # --- MODIFICATION ICI ---
    # On récupère les valeurs avec les nouveaux noms (request.temperature, request.turbidity)
    # MAIS on garde les noms de colonnes 'temperature' et 'turbidite' car le modèle joblib a été entraîné avec ces noms précis.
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
    import argparse
    import uvicorn

    parser = argparse.ArgumentParser(description="Run the Water Quality API")
    parser.add_argument("--port", type=int, default=8000, help="Port to run the server on")
    args = parser.parse_args()

    uvicorn.run(app, host="0.0.0.0", port=args.port)