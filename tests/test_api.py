import httpx
import time
import subprocess
import os
import signal
import sys

def test_api():
    # Start the server in a subprocess
    # We use a context manager to ensure it's killed
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "src.main:app", "--host", "127.0.0.1", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=os.getcwd()
    )
    
    time.sleep(10)  # Wait for server to start
    
    try:
        # Test GET /
        response = httpx.get("http://127.0.0.1:8000/")
        assert response.status_code == 200
        assert response.json()["message"] == "Water Quality Classification API is running"
        print("GET / test passed!")
        
        # Test POST /predict
        test_data = {
            "ph": 7.2,
            "temp": 25.0,
            "turb": 1.5
        }
        response = httpx.post("http://127.0.0.1:8000/predict", json=test_data)
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "prediction_value" in data
        assert data["data"]["ph"] == 7.2
        print(f"POST /predict test passed! Prediction: {data['status']}")
        
    finally:
        # Kill the server
        process.terminate()
        process.wait()

if __name__ == "__main__":
    try:
        test_api()
        print("All API tests passed!")
    except Exception as e:
        print(f"Tests failed: {e}")
        sys.exit(1)
