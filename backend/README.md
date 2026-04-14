# Solar Power Prediction Backend

Python Flask REST API for solar power output predictions using machine learning.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run Flask server
python app.py

# Server starts on http://localhost:5000
```

## Features

- **Three ML models**: Linear Regression, Random Forest, XGBoost
- **Automatic training**: Models train on first run
- **Performance metrics**: R², MAE, RMSE calculated automatically
- **Auto best model selection**: Ranked by R² score
- **CORS enabled**: Allows React frontend communication
- **Input validation**: All API inputs validated
- **Educational endpoints**: Learn solar physics

## Architecture

```
app.py
├── Data Loading
│   └── load_and_preprocess_data()
├── Model Training
│   └── train_models()
├── Model Loading
│   └── load_models()
└── REST API Endpoints
    ├── /health
    ├── /api/predict
    ├── /api/models
    └── /api/explain
```

## Dependencies

```
Flask==2.3.0              # Web framework
Flask-CORS==4.0.0        # CORS support
pandas==2.3.3            # Data processing
numpy==2.3.4             # Numerical computing
scikit-learn==1.3.0      # ML algorithms
xgboost==2.0.0           # Gradient boosting
joblib==1.3.0            # Model serialization
```

## Configuration

Copy `.env.example` to `.env` and customize:

```ini
FLASK_ENV=development     # development or production
FLASK_DEBUG=True          # Enable debug mode
HOST=0.0.0.0             # Listen on all interfaces
PORT=5000                # Port number
FRONT_END_URL=http://localhost:3000
```

## Model Details

### Training Process

1. **Data Loading**: Load 35,040 samples from CSV
2. **Feature Selection**: GHI, Temperature, Hour
3. **Data Splitting**: 80% train, 20% test
4. **Feature Scaling**: StandardScaler (mean=0, std=1)
5. **Model Training**:
   - Linear Regression (OLS)
   - Random Forest (100 trees, max_depth=15)
   - XGBoost (100 estimators, learning_rate=0.05)
6. **Evaluation**: R², MAE, RMSE on test set
7. **Selection**: Best model by R² score

### Model Performance (Typical)

| Model             | R² Score | MAE (W) | RMSE (W) | Speed       |
| ----------------- | -------- | ------- | -------- | ----------- |
| Linear Regression | 0.85     | 156     | 203      | ⚡⚡⚡ Fast |
| Random Forest     | 0.91     | 98      | 143      | ⚡⚡ Medium |
| XGBoost           | 0.93     | 87      | 128      | ⚡ Good     |

**R² Score**: Coefficient of determination (0=bad, 1=perfect)
**MAE**: Mean Absolute Error - avg prediction error in Watts
**RMSE**: Root Mean Squared Error - penalizes large errors more

## API Endpoints

### 1. Health Check

```bash
curl http://localhost:5000/health
```

Response:

```json
{
  "status": "healthy",
  "models_loaded": true,
  "model_count": 3,
  "best_model": "XGBoost"
}
```

### 2. Predict Power Output

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "ghi": 600,
    "temperature": 25,
    "hour": 12
  }'
```

**Input Validation**:

- GHI: 0-1500 W/m²
- Temperature: -10 to 50 °C
- Hour: 0-23 (integer)

**Response**:

```json
{
  "success": true,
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
    "XGBoost": {
      "R2": 0.9256,
      "MAE": 87.12,
      "RMSE": 128.34
    }
  },
  "explanation": "At 12:00 (afternoon) with strong sunlight (GHI: 600 W/m²) and warm temperature (25°C), the panel efficiency is affected positively. Predicted power output: 2453 W (≈ 2.45 kW)"
}
```

### 3. Get Models Info

```bash
curl http://localhost:5000/api/models
```

Returns metrics for all trained models.

### 4. Learn Solar Physics

```bash
curl http://localhost:5000/api/explain
```

Educational endpoint with physics formulas and explanations.

## Data Processing Pipeline

### Load Data

```python
df = pd.read_csv('../dataset/solar_power_2017.csv')
# Shape: (35040, 19)
```

### Select Features

```python
features = ['GHI', 'Temperature', 'Hour']
X = df[features]
y = df['Power_Output']
```

### Handle Missing Values

```python
X = X.fillna(X.mean())  # Impute missing values
```

### Scale Features

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

### Train/Test Split

```python
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)
```

## Prediction Flow

```
User Input (GHI, Temp, Hour)
    ↓
Input Validation
    ↓
Feature Scaling (apply learned scaler)
    ↓
Model Inference (all 3 models)
    ↓
Post-processing (ensure non-negative)
    ↓
Generate Explanation
    ↓
JSON Response
```

## File Organization

```
backend/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── README.md             # This file
└── models/               # Trained models (auto-created)
    ├── linear_regression.joblib
    ├── random_forest.joblib
    ├── xgboost.joblib
    ├── scaler.joblib
    └── model_info.json
```

## Model Serialization

Models are saved using joblib:

```python
# Save
joblib.dump(model, 'models/xgboost.joblib')

# Load
model = joblib.load('models/xgboost.joblib')
```

## Error Handling

All endpoints include try-catch and return proper HTTP status codes:

- **400**: Bad request (invalid input)
- **404**: Endpoint not found
- **500**: Internal server error
- **200**: Success

## Performance Optimization

- Models are loaded once on startup
- Scaler is cached
- Predictions are computed synchronously
- No database calls needed
- Response time: < 100ms per prediction

## Development Notes

### Adding New Features

1. Add to feature selection in `load_and_preprocess_data()`
2. Update `feature_columns` global variable
3. Retrain models
4. Update frontend to accept new inputs

### Adding New Models

1. Create model in `train_models()` function
2. Add to results dictionary
3. Calculate metrics (R², MAE, RMSE)
4. Models automatically included in ensemble

### Logging

```python
# Add debug logging
app.logger.debug(f"Prediction for GHI={ghi}")
```

## Testing

```bash
# Test endpoint with sample data
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"ghi": 500, "temperature": 25, "hour": 12}'
```

## Production Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Environment Variables

```bash
export FLASK_ENV=production
export FLASK_DEBUG=False
python app.py
```

### CORS Configuration

Update CORS allowed origins in production:

```python
CORS(app, resources={r"/api/*": {"origins": ["https://yourdomain.com"]}})
```

## Monitoring

- Check model metrics on startup
- Monitor error rate in logs
- Track prediction latency
- Validate input distributions

## Troubleshooting

**Models not training**

- Check dataset path: `../dataset/solar_power_2017.csv`
- Verify pandas/sklearn installed

**CORS errors in React**

- Ensure Flask-CORS is installed
- Check frontend URL in environment

**Port already in use**

```bash
lsof -i :5000
kill -9 <PID>
```

## Next Steps

- Add real-time weather API integration
- Implement model retraining pipeline
- Add confidence intervals to predictions
- Support batch predictions
- Add model explainability (SHAP)
- Implement caching layer

---

**Built with Python Flask and scikit-learn**
