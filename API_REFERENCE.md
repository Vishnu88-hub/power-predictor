# Solar Power Prediction - API Reference

Complete REST API documentation for the Solar Power Prediction backend.

## Base URL

```
http://localhost:5000
```

For production, replace with your deployed backend URL.

## Authentication

No authentication required. CORS is enabled for all endpoints.

## Response Format

All endpoints return JSON. Success responses include `"success": true`, errors include `"success": false` with an error message.

### Success Response

```json
{
  "success": true,
  "data": { ... }
}
```

### Error Response

```json
{
  "success": false,
  "error": "Error description"
}
```

## Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

Check if the backend is running and models are loaded.

**Parameters:** None

**Response (200 OK):**

```json
{
  "status": "healthy",
  "models_loaded": true,
  "model_count": 3,
  "best_model": "XGBoost"
}
```

**Example:**

```bash
curl http://localhost:5000/health
```

---

### 2. Predict Power Output ⭐

**Endpoint:** `POST /api/predict`

Predict solar panel power output based on input conditions.

**Parameters:**

| Parameter   | Type    | Range     | Required | Description                         |
| ----------- | ------- | --------- | -------- | ----------------------------------- |
| ghi         | float   | 0-1500    | Yes      | Global Horizontal Irradiance (W/m²) |
| temperature | float   | -10 to 50 | Yes      | Ambient temperature (°C)            |
| hour        | integer | 0-23      | Yes      | Hour of day (24-hour format)        |

**Request Body Example:**

```json
{
  "ghi": 600,
  "temperature": 25,
  "hour": 12
}
```

**Response (200 OK):**

```json
{
  "success": true,
  "input": {
    "ghi": 600,
    "temperature": 25,
    "hour": 12
  },
  "predictions": {
    "best_model": {
      "model": "XGBoost",
      "power_watts": 2453.45,
      "power_kwh_per_day": 58.881
    },
    "ensemble": {
      "Linear Regression": 2401.23,
      "Random Forest": 2502.34,
      "XGBoost": 2453.45
    }
  },
  "model_metrics": {
    "Linear Regression": {
      "R2": 0.8523,
      "MAE": 156.23,
      "RMSE": 203.45
    },
    "Random Forest": {
      "R2": 0.9102,
      "MAE": 98.34,
      "RMSE": 142.56
    },
    "XGBoost": {
      "R2": 0.9256,
      "MAE": 87.12,
      "RMSE": 128.34
    }
  },
  "explanation": "At 12:00 (afternoon) with strong sunlight (GHI: 600 W/m²) and warm temperature (25°C), the panel efficiency is affected positively. Predicted power output: 2453 W (≈ 2.45 kW)"
}
```

**Error Response (400 Bad Request):**

```json
{
  "success": false,
  "error": "GHI must be between 0 and 1500 W/m²"
}
```

**Examples:**

Using cURL:

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "ghi": 600,
    "temperature": 25,
    "hour": 12
  }'
```

Using Python:

```python
import requests

response = requests.post(
    'http://localhost:5000/api/predict',
    json={
        'ghi': 600,
        'temperature': 25,
        'hour': 12
    }
)

print(response.json()['predictions']['best_model']['power_watts'])
```

Using JavaScript:

```javascript
const response = await fetch("http://localhost:5000/api/predict", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    ghi: 600,
    temperature: 25,
    hour: 12,
  }),
});

const data = await response.json();
console.log(data.predictions.best_model.power_watts);
```

---

### 3. Get Models Information

**Endpoint:** `GET /api/models`

Get information about all trained models and their performance metrics.

**Parameters:** None

**Response (200 OK):**

```json
{
  "success": true,
  "best_model": "XGBoost",
  "features": ["GHI", "Temperature", "Hour"],
  "metrics": {
    "Linear Regression": {
      "R2": 0.8523,
      "MAE": 156.23,
      "RMSE": 203.45
    },
    "Random Forest": {
      "R2": 0.9102,
      "MAE": 98.34,
      "RMSE": 142.56
    },
    "XGBoost": {
      "R2": 0.9256,
      "MAE": 87.12,
      "RMSE": 128.34
    }
  },
  "models": ["Linear Regression", "Random Forest", "XGBoost"]
}
```

**Example:**

```bash
curl http://localhost:5000/api/models
```

---

### 4. Learn Solar Physics

**Endpoint:** `GET /api/explain`

Get educational information about solar power generation and the factors affecting it.

**Parameters:** None

**Response (200 OK):**

```json
{
  "success": true,
  "factors": {
    "GHI": {
      "name": "Global Horizontal Irradiance",
      "unit": "W/m²",
      "range": "0-1200",
      "effect": "Directly increases power output - more sunlight = more electricity",
      "physics": "Solar radiation received at panel surface"
    },
    "Temperature": {
      "name": "Ambient Temperature",
      "unit": "°C",
      "range": "-10 to 50",
      "effect": "Higher temperature reduces efficiency (~0.45% per °C above 25°C)",
      "physics": "Higher temp = higher resistance in semiconductor, lower voltage output"
    },
    "Hour": {
      "name": "Hour of Day",
      "unit": "0-23 (24-hour format)",
      "range": "0-23",
      "effect": "Determines sun position - peak production at midday (11-15)",
      "physics": "Sun elevation angle affects irradiance intensity"
    }
  },
  "formulas": {
    "power": "P = GHI × Panel_Area × Efficiency",
    "efficiency": "η = η₀ × (1 - γ × (T - 25°C))",
    "where": {
      "P": "Power output (W)",
      "GHI": "Global Horizontal Irradiance",
      "η₀": "Reference efficiency at 25°C",
      "γ": "Temperature coefficient (typically -0.45% per °C)"
    }
  }
}
```

**Example:**

```bash
curl http://localhost:5000/api/explain
```

---

## Input Validation

All inputs are validated on the server. Validation rules:

| Parameter   | Validation                    |
| ----------- | ----------------------------- |
| ghi         | float, 0 ≤ ghi ≤ 1500         |
| temperature | float, -10 ≤ temperature ≤ 50 |
| hour        | integer, 0 ≤ hour ≤ 23        |

**Example invalid request:**

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"ghi": 2000, "temperature": 25, "hour": 12}'
```

Response (400):

```json
{
  "success": false,
  "error": "GHI must be between 0 and 1500 W/m²"
}
```

---

## HTTP Status Codes

| Code | Meaning                            | Example                   |
| ---- | ---------------------------------- | ------------------------- |
| 200  | OK - Request successful            | Valid prediction returned |
| 400  | Bad Request - Invalid input        | GHI out of range          |
| 404  | Not Found - Endpoint doesn't exist | `/api/unknown`            |
| 500  | Server Error - Backend error       | Dataset not found         |

---

## Rate Limiting

No rate limiting is enforced. For production deployment, consider adding rate limiting.

## CORS

CORS is enabled for all origins. You can call this API from any frontend URL.

To restrict to specific origins, modify `app.py`:

```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST"],
        "allow_headers": ["Content-Type"]
    }
})
```

## Error Handling

All errors return a JSON response with `"success": false` and an error message.

Common errors:

| Error                      | Cause                       | Solution                        |
| -------------------------- | --------------------------- | ------------------------------- |
| "Missing fields: X"        | Required field not provided | Include all required fields     |
| "Invalid input types: X"   | Field type mismatch         | Send correct types (float, int) |
| "GHI must be between..."   | Input out of range          | Adjust input to valid range     |
| "Internal server error: X" | Backend error               | Check backend logs              |

## Performance

- **Prediction latency**: < 100ms per request
- **Model loading time**: ~2 seconds on startup
- **Simultaneous requests**: Limited by gunicorn workers (typically 4)

For production, use Gunicorn with multiple workers:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Data Types

All numeric values are returned as numbers (not strings).

- Integers: `12` (not `"12"`)
- Floats: `25.5` (not `"25.5"`)
- Booleans: `true`/`false` (not `"true"`/`"false"`)

## Testing the API

### Using Postman

1. Open Postman
2. Create new POST request
3. URL: `http://localhost:5000/api/predict`
4. Body (raw JSON):
   ```json
   {
     "ghi": 600,
     "temperature": 25,
     "hour": 12
   }
   ```
5. Click Send

### Using Thunder Client (VS Code)

1. Install Thunder Client extension
2. New request → POST
3. URL: `http://localhost:5000/api/predict`
4. Body (JSON)
5. Send

### Automated Testing

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

# Test health
health = requests.get(f"{BASE_URL.replace('/api', '')}/health").json()
print("Health:", health['status'])

# Test prediction
pred = requests.post(
    f"{BASE_URL}/predict",
    json={'ghi': 600, 'temperature': 25, 'hour': 12}
).json()
print("Prediction:", pred['predictions']['best_model'])

# Test models
models = requests.get(f"{BASE_URL}/models").json()
print("Best model:", models['best_model'])
```

---

## Version

API Version: 1.0\
Last Updated: 2026-04-14\
Backend: Flask 2.3.0\
Models: scikit-learn, XGBoost

---

**For support, refer to backend README.md**
