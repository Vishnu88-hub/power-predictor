"""
Flask backend for Solar Power Prediction API
Trains ML models and provides REST endpoints for predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import json
from pathlib import Path
import traceback

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configuration
MODEL_DIR = Path(__file__).parent / 'models'
MODEL_DIR.mkdir(exist_ok=True)
DATASET_PATH = Path(__file__).parent.parent / 'dataset' / 'solar_power_2017.csv'

# Global variables for models
models = {}
scaler = None
feature_columns = ['GHI', 'Temperature', 'Hour']
best_model_name = None

# ============================================================================
# Data Loading and Preprocessing
# ============================================================================

def load_and_preprocess_data():
    """Load dataset and preprocess for training"""
    print(f"Loading dataset from {DATASET_PATH}...")

    # Load data
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset shape: {df.shape}")

    # Select features
    X = df[feature_columns].copy()
    y = df['Power_Output'].copy()

    # Handle missing values (if any)
    X = X.fillna(X.mean())
    y = y.fillna(y.mean())

    print(f"Features shape: {X.shape}")
    print(f"Target shape: {y.shape}")
    print(f"Target stats - Min: {y.min():.2f}, Max: {y.max():.2f}, Mean: {y.mean():.2f}")

    return X, y


def train_models(X, y):
    """Train multiple ML models and select the best one"""
    global models, scaler, best_model_name

    print("\n" + "="*70)
    print("TRAINING MACHINE LEARNING MODELS")
    print("="*70)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    results = {}

    # -----------------------------------------------------------------------
    # Linear Regression
    # -----------------------------------------------------------------------
    print("\n1. Training Linear Regression...")
    lr_model = LinearRegression()
    lr_model.fit(X_train_scaled, y_train)
    y_pred_lr = lr_model.predict(X_test_scaled)

    lr_r2 = r2_score(y_test, y_pred_lr)
    lr_mae = mean_absolute_error(y_test, y_pred_lr)
    lr_rmse = np.sqrt(mean_squared_error(y_test, y_pred_lr))

    results['Linear Regression'] = {
        'model': lr_model,
        'R2': lr_r2,
        'MAE': lr_mae,
        'RMSE': lr_rmse
    }

    print(f"   R² Score: {lr_r2:.4f}")
    print(f"   MAE: {lr_mae:.2f} W")
    print(f"   RMSE: {lr_rmse:.2f} W")

    # -----------------------------------------------------------------------
    # Random Forest
    # -----------------------------------------------------------------------
    print("\n2. Training Random Forest...")
    rf_model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        random_state=42,
        n_jobs=-1
    )
    rf_model.fit(X_train_scaled, y_train)
    y_pred_rf = rf_model.predict(X_test_scaled)

    rf_r2 = r2_score(y_test, y_pred_rf)
    rf_mae = mean_absolute_error(y_test, y_pred_rf)
    rf_rmse = np.sqrt(mean_squared_error(y_test, y_pred_rf))

    results['Random Forest'] = {
        'model': rf_model,
        'R2': rf_r2,
        'MAE': rf_mae,
        'RMSE': rf_rmse
    }

    print(f"   R² Score: {rf_r2:.4f}")
    print(f"   MAE: {rf_mae:.2f} W")
    print(f"   RMSE: {rf_rmse:.2f} W")

    # -----------------------------------------------------------------------
    # XGBoost
    # -----------------------------------------------------------------------
    print("\n3. Training XGBoost...")
    xgb_model = XGBRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=6,
        random_state=42,
        verbose=0
    )
    xgb_model.fit(X_train_scaled, y_train)
    y_pred_xgb = xgb_model.predict(X_test_scaled)

    xgb_r2 = r2_score(y_test, y_pred_xgb)
    xgb_mae = mean_absolute_error(y_test, y_pred_xgb)
    xgb_rmse = np.sqrt(mean_squared_error(y_test, y_pred_xgb))

    results['XGBoost'] = {
        'model': xgb_model,
        'R2': xgb_r2,
        'MAE': xgb_mae,
        'RMSE': xgb_rmse
    }

    print(f"   R² Score: {xgb_r2:.4f}")
    print(f"   MAE: {xgb_mae:.2f} W")
    print(f"   RMSE: {xgb_rmse:.2f} W")

    # -----------------------------------------------------------------------
    # Select Best Model
    # -----------------------------------------------------------------------
    print("\n" + "="*70)
    print("MODEL PERFORMANCE COMPARISON")
    print("="*70)
    print(f"{'Model':<20} {'R² Score':<15} {'MAE (W)':<15} {'RMSE (W)':<15}")
    print("-" * 65)

    for model_name, metrics in results.items():
        print(f"{model_name:<20} {metrics['R2']:<15.4f} {metrics['MAE']:<15.2f} {metrics['RMSE']:<15.2f}")

    # Best model based on R² score (primary metric)
    best_model_name = max(results, key=lambda x: results[x]['R2'])
    print(f"\n✓ Best Model: {best_model_name}")
    print(f"  R² = {results[best_model_name]['R2']:.4f}")

    # Save models
    for name, data in results.items():
        model_path = MODEL_DIR / f'{name.lower().replace(" ", "_")}.joblib'
        joblib.dump(data['model'], model_path)
        print(f"  Saved: {model_path}")

    # Save scaler
    scaler_path = MODEL_DIR / 'scaler.joblib'
    joblib.dump(scaler, scaler_path)
    print(f"  Saved: {scaler_path}")

    # Save model info
    model_info = {
        'best_model': best_model_name,
        'features': feature_columns,
        'metrics': {
            name: {
                'R2': float(data['R2']),
                'MAE': float(data['MAE']),
                'RMSE': float(data['RMSE'])
            }
            for name, data in results.items()
        }
    }

    info_path = MODEL_DIR / 'model_info.json'
    with open(info_path, 'w') as f:
        json.dump(model_info, f, indent=2)

    print(f"  Saved: {info_path}")
    print("="*70 + "\n")

    models = {name: data['model'] for name, data in results.items()}
    return models, scaler, best_model_name


def load_models():
    """Load pre-trained models from disk"""
    global models, scaler, best_model_name

    print("Loading pre-trained models...")

    # Load scaler
    scaler_path = MODEL_DIR / 'scaler.joblib'
    if scaler_path.exists():
        scaler = joblib.load(scaler_path)
        print(f"  Loaded scaler from {scaler_path}")
    else:
        print("  ⚠ Scaler not found, will retrain")
        return False

    # Load models
    model_files = [
        ('Linear Regression', 'linear_regression.joblib'),
        ('Random Forest', 'random_forest.joblib'),
        ('XGBoost', 'xgboost.joblib')
    ]

    for model_name, filename in model_files:
        model_path = MODEL_DIR / filename
        if model_path.exists():
            models[model_name] = joblib.load(model_path)
            print(f"  Loaded {model_name}")
        else:
            print(f"  ⚠ {model_name} not found")

    # Load model info
    info_path = MODEL_DIR / 'model_info.json'
    if info_path.exists():
        with open(info_path, 'r') as f:
            model_info = json.load(f)
            best_model_name = model_info['best_model']
            print(f"  Best model: {best_model_name}")

    return len(models) == 3


# ============================================================================
# REST API Endpoints
# ============================================================================

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': len(models) > 0,
        'model_count': len(models),
        'best_model': best_model_name
    })


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Predict solar power output
    Expected JSON input:
    {
        "ghi": float,          # Global Horizontal Irradiance (W/m²)
        "temperature": float,  # Temperature (°C)
        "hour": int           # Hour of day (0-23)
    }

    Returns:
    {
        "success": bool,
        "predictions": {
            "best_model": float,
            "linear_regression": float,
            "random_forest": float,
            "xgboost": float
        },
        "metrics": {...},
        "explanation": str
    }
    """
    try:
        # Get JSON data
        data = request.get_json()

        # Validate input
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400

        required_fields = ['ghi', 'temperature', 'hour']
        missing_fields = [f for f in required_fields if f not in data]

        if missing_fields:
            return jsonify({
                'success': False,
                'error': f'Missing fields: {", ".join(missing_fields)}'
            }), 400

        # Extract and validate inputs
        try:
            ghi = float(data['ghi'])
            temperature = float(data['temperature'])
            hour = int(data['hour'])
        except (ValueError, TypeError) as e:
            return jsonify({
                'success': False,
                'error': f'Invalid input types: {str(e)}'
            }), 400

        # Validate ranges
        if not (0 <= ghi <= 1500):
            return jsonify({
                'success': False,
                'error': 'GHI must be between 0 and 1500 W/m²'
            }), 400

        if not (-10 <= temperature <= 50):
            return jsonify({
                'success': False,
                'error': 'Temperature must be between -10 and 50 °C'
            }), 400

        if not (0 <= hour <= 23):
            return jsonify({
                'success': False,
                'error': 'Hour must be between 0 and 23'
            }), 400

        # Prepare features
        X_input = np.array([[ghi, temperature, hour]])
        X_scaled = scaler.transform(X_input)

        # Make predictions with all models
        predictions = {}
        for model_name, model in models.items():
            pred = float(model.predict(X_scaled)[0])
            pred = max(0, pred)  # Power can't be negative
            predictions[model_name] = round(pred, 2)

        # Load metrics for all models
        info_path = MODEL_DIR / 'model_info.json'
        metrics = {}
        if info_path.exists():
            with open(info_path, 'r') as f:
                model_info = json.load(f)
                metrics = model_info.get('metrics', {})

        # Generate explanation
        explanation = generate_explanation(ghi, temperature, hour, predictions[best_model_name])

        return jsonify({
            'success': True,
            'input': {
                'ghi': ghi,
                'temperature': temperature,
                'hour': hour
            },
            'predictions': {
                'best_model': {
                    'model': best_model_name,
                    'power_watts': predictions[best_model_name],
                    'power_kwh_per_day': round(predictions[best_model_name] * 24 / 1000, 3)
                },
                'ensemble': predictions
            },
            'model_metrics': metrics,
            'explanation': explanation
        })

    except Exception as e:
        print(f"Error in /predict endpoint: {traceback.format_exc()}")
        return jsonify({
            'success': False,
            'error': f'Internal server error: {str(e)}'
        }), 500


@app.route('/api/models', methods=['GET'])
def get_models():
    """Get available models and their metrics"""
    try:
        info_path = MODEL_DIR / 'model_info.json'

        if not info_path.exists():
            return jsonify({
                'success': False,
                'error': 'Model information not found'
            }), 404

        with open(info_path, 'r') as f:
            model_info = json.load(f)

        return jsonify({
            'success': True,
            'best_model': model_info['best_model'],
            'features': model_info['features'],
            'metrics': model_info['metrics'],
            'models': list(model_info['metrics'].keys())
        })

    except Exception as e:
        print(f"Error in /models endpoint: {traceback.format_exc()}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/explain', methods=['GET'])
def explain():
    """Educational endpoint explaining solar physics"""
    return jsonify({
        'success': True,
        'factors': {
            'GHI': {
                'name': 'Global Horizontal Irradiance',
                'unit': 'W/m²',
                'range': '0-1200',
                'effect': 'Directly increases power output - more sunlight = more electricity',
                'physics': 'Solar radiation received at panel surface'
            },
            'Temperature': {
                'name': 'Ambient Temperature',
                'unit': '°C',
                'range': '-10 to 50',
                'effect': 'Higher temperature reduces efficiency (~0.45% per °C above 25°C)',
                'physics': 'Higher temp = higher resistance in semiconductor, lower voltage output'
            },
            'Hour': {
                'name': 'Hour of Day',
                'unit': '0-23 (24-hour format)',
                'range': '0-23',
                'effect': 'Determines sun position - peak production at midday (11-15)',
                'physics': 'Sun elevation angle affects irradiance intensity'
            }
        },
        'formulas': {
            'power': 'P = GHI × Panel_Area × Efficiency',
            'efficiency': 'η = η₀ × (1 - γ × (T - 25°C))',
            'where': {
                'P': 'Power output (W)',
                'GHI': 'Global Horizontal Irradiance',
                'η₀': 'Reference efficiency at 25°C',
                'γ': 'Temperature coefficient (typically -0.45% per °C)'
            }
        }
    })


def generate_explanation(ghi, temperature, hour, power_output):
    """Generate a natural language explanation of predictions"""
    time_period = "early morning" if hour < 6 else "morning" if hour < 12 else "afternoon" if hour < 18 else "evening"

    if ghi < 100:
        sun_status = "very low sunlight"
    elif ghi < 300:
        sun_status = "low sunlight"
    elif ghi < 600:
        sun_status = "moderate sunlight"
    elif ghi < 900:
        sun_status = "strong sunlight"
    else:
        sun_status = "very strong sunlight"

    if temperature < 0:
        temp_status = "extremely cold"
    elif temperature < 10:
        temp_status = "cold"
    elif temperature < 20:
        temp_status = "cool"
    elif temperature < 30:
        temp_status = "warm"
    else:
        temp_status = "hot"

    efficiency_impact = "negatively" if temperature > 25 else "positively"

    return (f"At {hour}:00 ({time_period}) with {sun_status} (GHI: {ghi} W/m²) "
            f"and {temp_status} temperature ({temperature}°C), the panel efficiency is "
            f"affected {efficiency_impact}. Predicted power output: {power_output:.0f} W "
            f"(≈ {power_output/1000:.2f} kW)")


# ============================================================================
# Application Initialization
# ============================================================================

@app.before_request
def initialize():
    """Initialize models on first request"""
    global models, scaler, best_model_name

    if len(models) == 0:
        # Try to load pre-trained models
        if not load_models():
            # If not found, train new models
            print("No pre-trained models found. Training new models...")
            X, y = load_and_preprocess_data()
            train_models(X, y)


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found',
        'available_endpoints': [
            '/health',
            '/api/predict',
            '/api/models',
            '/api/explain'
        ]
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Load initial models
    print("Initializing application...")
    if not load_models():
        print("Training models...")
        X, y = load_and_preprocess_data()
        train_models(X, y)

    # Run Flask app
    print("\nStarting Flask server on http://localhost:5000")
    print("Available endpoints:")
    print("  - GET  /health")
    print("  - POST /api/predict")
    print("  - GET  /api/models")
    print("  - GET  /api/explain")
    print("\nPress Ctrl+C to stop the server\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
