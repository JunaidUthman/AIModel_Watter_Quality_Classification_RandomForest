---
title: Water Quality Classification API
emoji: 💧
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
license: mit
---

# Water Quality Classification API

This is a FastAPI-based API for classifying water quality as either **SAINE (Healthy)** or **POLLUÉE (Polluted)** based on pH, Temperature, and Turbidity.

## API Usage

## API Link

https://junaiduth-watter-quality-classification-random-forrest.hf.space/

### Endpoint: `POST /predict`

**Request Body:**
```json
{
  "ph": 7.2,
  "temperature": 25.5,
  "turbidity": 3.1
}
```

**Response:**
```json
{
  "status": "SAINE",
  "prediction_value": 1,
  "data": {
    "ph": 7.2,
    "temperature": 25.5,
    "turbidity": 3.1
  }
}
```
