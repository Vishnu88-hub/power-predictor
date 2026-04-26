# ☀️ Solar Power Prediction - Full Stack Application

A complete AI-powered web application for predicting solar panel power output using machine learning. Built with React, Flask, and scikit-learn.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Development](#development)
- [API Documentation](#api-documentation)
- [ML Models](#ml-models)
- [Deployment](#deployment)
- [Contributing](#contributing)

## 🌟 Overview

This application predicts solar panel power output based on:

- **Global Horizontal Irradiance (GHI)**: Sunlight intensity
- **Temperature**: Ambient/panel temperature
- **Hour of Day**: Time-based sun position

The system uses three trained ML models (Linear Regression, Random Forest, XGBoost) and selects the best performing one for predictions.

### Real-World Applications

- Solar farm energy forecasting
- Grid planning and demand prediction
- Solar installation ROI estimation
- Energy storage optimization

## ✨ Features

### Backend (Python Flask)

- ✅ Machine Learning Pipeline (Training & Inference)
- ✅ Three ML Models (Linear Regression, Random Forest, XGBoost)
- ✅ RESTful API with CORS support
- ✅ Input validation and error handling
- ✅ Model performance metrics (R², MAE, RMSE)
- ✅ Educational endpoint explaining solar physics
- ✅ Automatic model selection based on performance

### Frontend (React)

- ✅ Interactive input sliders and controls
- ✅ Real-time power output predictions
- ✅ Auto-simulation mode
- ✅ Multi-chart visualizations
  - Power vs Hour of Day
  - Power vs GHI (Irradiance)
  - Model Comparison
- ✅ Model performance metrics table
- ✅ Educational tooltips
- ✅ Mobile responsive design
- ✅ Loading states and error handling
- ✅ Modern, gradient-based UI

### Dataset

- 35,040 hourly records (entire 2017)
- Generated based on solar physics models
- Features: GHI, Temperature, Hour, and 15+ meteorological variables
- Power output computed using realistic panel efficiency models

## 🛠 Tech Stack

### Backend

- **Framework**: Flask (Python)
- **ML Libraries**: scikit-learn, XGBoost, pandas, numpy
- **API**: REST with JSON
- **CORS**: Flask-CORS

### Frontend

- **Framework**: React 19
- **Charting**: Recharts
- **HTTP Client**: Axios
- **Styling**: CSS3 with gradients and flexbox
- **Build Tool**: Create React App

### ML Models

- Linear Regression (baseline)
- Random Forest (ensemble)
- XGBoost (gradient boosting)

## 📁 Project Structure

```
UE project/
├── dataset/
│   ├── solar_power_2017.csv          # Generated dataset (35K rows)
│   └── generate_dataset.py           # Dataset generation script
│
├── backend/
│   ├── app.py                        # Flask application
│   ├── requirements.txt              # Python dependencies
│   ├── .env.example                  # Environment configuration
│   └── models/                       # Trained models (generated on first run)
│       ├── linear_regression.joblib
│       ├── random_forest.joblib
│       ├── xgboost.joblib
│       ├── scaler.joblib
│       └── model_info.json
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js                    # Main React component
│   │   ├── App.css                   # Styling
│   │   ├── index.js
│   │   └── index.css
│   ├── package.json
│   └── .env                          # Frontend configuration
│
└── README.md                         # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ (for backend)
- Node.js 14+ (for frontend)
- npm or yarn

### 1. Clone and Setup Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Copy environment configuration
cp .env.example .env

# Run Flask server
python app.py
```

The server will:

1. Load/train ML models automatically
2. Start on `http://localhost:5000`
3. Print model metrics during training

### 2. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Copy environment configuration (optional)
cp .env.example .env

# Start development server
npm start
```

The app will open at `http://localhost:3000`

### 3. Make a Prediction

Use the UI to:

1. Adjust GHI (0-1200 W/m²) with slider
2. Set Temperature (-10 to 50 °C)
3. Select Hour of Day (0-23)
4. Click "Predict Power Output"

## 💻 Development

### Backend Development

```bash
cd backend

# Install dev dependencies
pip install -r requirements.txt

# Run in debug mode
python app.py

# The app will auto-reload on changes
```

### Frontend Development

```bash
cd frontend

# Run in development mode
npm start

# Run tests
npm test

# Build for production
npm run build
```

### Dataset Generation

```bash
cd dataset
python generate_dataset.py

# Creates solar_power_2017.csv with realistic synthetic data
```

## 📡 API Documentation

### Base URL

```
http://localhost:5000/api
```

### Endpoints

#### 1. Health Check

```
GET /health

Response:
{
  "status": "healthy",
  "models_loaded": true,
  "model_count": 3,
  "best_model": "XGBoost"
}
```

#### 2. Predict Power Output ⭐

```
POST /api/predict

Request Body:
{
  "ghi": 600,           // W/m² (0-1200)
  "temperature": 25,    // °C (-10 to 50)
  "hour": 12            // 0-23
}

Response:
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
    "Linear Regression": {"R2": 0.8523, "MAE": 156.23, "RMSE": 203.45},
    "Random Forest": {"R2": 0.9102, "MAE": 98.34, "RMSE": 142.56},
    "XGBoost": {"R2": 0.9256, "MAE": 87.12, "RMSE": 128.34}
  },
  "explanation": "At 12:00 (afternoon) with strong sunlight..."
}
```

#### 3. Get Models Info

```
GET /api/models

Response:
{
  "success": true,
  "best_model": "XGBoost",
  "features": ["GHI", "Temperature", "Hour"],
  "metrics": { ... },
  "models": ["Linear Regression", "Random Forest", "XGBoost"]
}
```

#### 4. Learn Solar Physics

```
GET /api/explain

Response:
{
  "success": true,
  "factors": {
    "GHI": {
      "name": "Global Horizontal Irradiance",
      "unit": "W/m²",
      "effect": "Directly increases power output..."
    },
    ...
  },
  "formulas": { ... }
}
```

## 🤖 ML Models

### Model Comparison

| Model                 | Strengths                       | Use Case              |
| --------------------- | ------------------------------- | --------------------- |
| **Linear Regression** | Fast, interpretable, baseline   | Quick estimates       |
| **Random Forest**     | Handles non-linearity, robust   | Production-grade      |
| **XGBoost**           | Highest accuracy, fast training | Real-time predictions |

### Training Data

- **Size**: 35,040 hourly records (365 days × 24 hours × 4 measurements)
- **Time Period**: Full year 2017
- **Features**: GHI, Temperature, Hour + 16 meteorological variables
- **Target**: Solar panel power output (Watts)

### Model Selection

Models are automatically ranked by **R² score** (coefficient of determination):

- Best model is used for frontend predictions
- All models' predictions are returned for comparison
- Metrics include: R², MAE, RMSE

## 🚢 Deployment

### Frontend Deployment (Vercel/Netlify)

#### Vercel

```bash
cd frontend
npm install -g vercel
vercel

# Update .env with production backend URL
REACT_APP_API_URL=https://your-backend.com/api
```

#### Netlify

```bash
cd frontend
npm run build
# Drag & drop the build/ folder to Netlify
# Set environment variables in Netlify dashboard
```

### Backend Deployment (Render/Railway)

#### Render

1. Connect GitHub repository
2. Create new Web Service
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python app.py`
5. Set Environment Variables:
   ```
   FLASK_ENV=production
   PORT=5000
   ```

#### Railway

```bash
# Create railway.json
railway init
railway up

# Or use railway CLI directly
```

#### Environment Variables

```ini
FLASK_ENV=production
FLASK_DEBUG=False
HOST=0.0.0.0
PORT=5000
FRONT_END_URL=https://your-frontend.vercel.app
```

## 🔐 Security Considerations

- Input validation on all API endpoints
- CORS properly configured for frontend
- Error messages don't expose sensitive info
- No credentials in code (use .env files)
- Type validation for ML inputs

## 📊 Solar Physics Background

### Key Concepts

**Global Horizontal Irradiance (GHI)**

- Total solar radiation on a horizontal surface
- Peak: ~1000 W/m² on clear summer day at noon
- Varies with: time of day, season, cloud cover

**Panel Efficiency**

- Typical silicon panels: 15-20% efficient
- Formula: η = η₀ × (1 - γ × (T - 25°C))
  - γ (temperature coefficient) ≈ -0.45%/°C
  - Higher temperature = lower efficiency

**Power Output**

- Watts = GHI × Panel Area × Efficiency
- Example: 500 W/m² × 25 m² × 18% = 2,250 W

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/  # If test suite exists
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 📝 API Examples

### Python

```python
import requests

response = requests.post(
    'http://localhost:5000/api/predict',
    json={
        'ghi': 800,
        'temperature': 28,
        'hour': 14
    }
)

print(response.json()['predictions']['best_model'])
```

### JavaScript/Fetch

```javascript
const prediction = await fetch("http://localhost:5000/api/predict", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    ghi: 800,
    temperature: 28,
    hour: 14,
  }),
}).then((r) => r.json());

console.log(prediction.predictions.best_model.power_watts);
```

### cURL

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"ghi": 800, "temperature": 28, "hour": 14}'
```

## 🐛 Troubleshooting

### Backend Issues

**Models not training**

- Check if dataset exists: `ls dataset/solar_power_2017.csv`
- Ensure pandas/sklearn installed: `pip install -r requirements.txt`

**Port 5000 already in use**

```bash
# Find process
lsof -i :5000
# Kill process
kill -9 <PID>
```

### Frontend Issues

**"Cannot GET /api/predict"**

- Check backend is running on port 5000
- Verify CORS is enabled
- Check network tab in DevTools

**Blank charts**

- Wait for initial data load (10-20 seconds)
- Check browser console for errors
- Verify API responses in Network tab

## 📚 Resources

- [Sklearn Documentation](https://scikit-learn.org)
- [React Documentation](https://react.dev)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Recharts Documentation](https://recharts.org)
- [Solar Radiation Models](https://pvlib-python.readthedocs.io/)

## 📄 License

This project is provided as-is for educational and research purposes.

## 🤝 Contributing

To extend or improve:

1. Add new features to `backend/app.py`
2. Update UI components in `frontend/src/`
3. Train models with larger datasets
4. Integrate real weather APIs for live data

## 📧 Support

For issues or questions:

1. Check the API documentation above
2. Review error messages in browser console
3. Check Flask server output for details
4. Verify environment configuration

---

**Built with ❤️ using React, Flask, and Machine Learning**
#   P o w e r - P r e d i c t o r  
 #   p o w e r - p r e d i c t o r  
 #   p o w e r - p r e d i c t o r  
 