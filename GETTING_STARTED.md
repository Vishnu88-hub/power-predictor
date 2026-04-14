# ☀️ Solar Power Prediction - Getting Started Guide

Complete instructions to run the solar power prediction application locally and deploy it to production.

## 📋 Prerequisites

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 14+** - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)

Verify installation:

```bash
python --version    # Should be 3.8+
node --version      # Should be 14+
npm --version       # Should be 6+
```

## 🚀 Local Development Setup

### Step 1: Clone/Navigate to Project

```bash
cd "UE project"
```

### Step 2: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Edit .env if needed (defaults are fine for local development)

# Run Flask server
python app.py
```

Expected output:

```
Loading pre-trained models...
Initializing application...
Starting Flask server on http://localhost:5000
Available endpoints:
  - GET  /health
  - POST /api/predict
  - GET  /api/models
  - GET  /api/explain
```

✅ Backend is running on http://localhost:5000

### Step 3: Frontend Setup (New Terminal)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Optionally, update .env if needed
# cp .env.example .env

# Start React development server
npm start
```

Expected output:

```
Compiled successfully!

You can now view frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://xxx.xxx.xxx.xxx:3000
```

✅ Frontend is running on http://localhost:3000

### Step 4: Test the Application

1. Open http://localhost:3000 in your browser
2. The React app should load with the solar prediction interface
3. Try adjusting inputs and clicking "Predict Power Output"
4. Charts should populate after a few seconds

## 🔧 Configuration Files

### Backend (.env)

Located at: `backend/.env`

```ini
FLASK_ENV=development
FLASK_DEBUG=True
HOST=0.0.0.0
PORT=5000
FRONT_END_URL=http://localhost:3000
```

### Frontend (.env)

Located at: `frontend/.env`

```ini
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENV=development
```

## 📊 Dataset

The dataset is automatically generated on first run:

```bash
cd dataset
python generate_dataset.py
```

Output: `solar_power_2017.csv` (35K rows of hourly solar data)

## 🧪 Testing Endpoints

### Test Backend Health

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

### Test Prediction

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "ghi": 600,
    "temperature": 25,
    "hour": 12
  }'
```

### Get Model Metrics

```bash
curl http://localhost:5000/api/models
```

## 🚢 Production Deployment

### Option 1: Deploy Backend to Render

1. Create account at https://render.com/
2. Connect GitHub repository
3. Create new Web Service
4. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
5. Set environment variables in Render dashboard:
   ```
   FLASK_ENV=production
   FLASK_DEBUG=False
   FRONT_END_URL=<your-frontend-url>
   ```
6. Deploy!

**Note your backend URL** (e.g., https://solar-api.onrender.com)

### Option 2: Deploy Backend to Railway

```bash
npm install -g railway
railway login
railway init
railway up
```

### Frontend Deployment: Vercel

1. **Prepare for production**

   ```bash
   cd frontend

   # Update .env for production
   cat > .env.production <<EOF
   REACT_APP_API_URL=https://your-backend-url/api
   REACT_APP_ENV=production
   EOF
   ```

2. **Deploy to Vercel**

   ```bash
   npm install -g vercel
   cd frontend
   vercel
   ```

3. **During deployment, Vercel will ask:**
   - Set project name
   - Confirm directory to deploy (select `frontend`)
   - Environment variables will be read automatically

### Frontend Deployment: Netlify

1. **Build the app**

   ```bash
   cd frontend
   npm run build
   ```

2. **Drag and drop**
   - Go to https://netlify.com/
   - Drag the `build/` folder to Netlify

3. **Set environment variables**
   - In Netlify dashboard → Build & Deploy → Environment
   - Add: `REACT_APP_API_URL=<your-backend-url>/api`

4. **Deploy!**

### Frontend Deployment: GitHub Pages

```bash
cd frontend

# Add to package.json:
# "homepage": "https://yourusername.github.io/repo-name"

npm run build
npm install -g gh-pages
npm run deploy
```

## 🔌 Environment Variables Summary

### Backend

| Variable      | Default               | Production             |
| ------------- | --------------------- | ---------------------- |
| FLASK_ENV     | development           | production             |
| FLASK_DEBUG   | True                  | False                  |
| HOST          | 0.0.0.0               | 0.0.0.0                |
| PORT          | 5000                  | 5000 or from platform  |
| FRONT_END_URL | http://localhost:3000 | https://yourdomain.com |

### Frontend

| Variable          | Default                   | Production                     |
| ----------------- | ------------------------- | ------------------------------ |
| REACT_APP_API_URL | http://localhost:5000/api | https://api.yourdomain.com/api |
| REACT_APP_ENV     | development               | production                     |

## 📝 Common Issues and Solutions

### Port Already in Use

**Error**: `Address already in use`

```bash
# Find what's using port 5000
lsof -i :5000

# Kill it
kill -9 <PID>
```

### Backend Routes Returning 404

**Error**: `Cannot POST /api/predict`

Solutions:

1. Verify backend is running (`http://localhost:5000/health`)
2. Check CORS is enabled in `app.py`
3. Verify frontend .env points to correct backend URL

### Frontend Can't Connect to Backend

**Error**: `Failed to fetch prediction`

Solutions:

1. Backend must be running
2. Check CORS errors in browser console
3. Verify URL in frontend .env matches backend address
4. If using https backend, frontend must also use https (or use non-https for both)

### Models Not Training

**Error**: Models not found in `backend/models/`

Solutions:

1. Ensure dataset exists: `backend/../dataset/solar_power_2017.csv`
2. Check Python dependencies: `pip install -r requirements.txt`
3. Run `python backend/app.py` to trigger training on first run

### ModuleNotFoundError

**Error**: `No module named 'xgboost'`

Solution:

```bash
pip install -r requirements.txt
# or
pip install xgboost scikit-learn flask-cors
```

### npm ERR! in Frontend

**Error**: `npm ERR! code ERESOLVE`

Solution:

```bash
cd frontend
npm install --legacy-peer-deps
```

## 📚 Project Structure Reference

```
UE project/
├── dataset/
│   ├── solar_power_2017.csv    ← Generated dataset
│   └── generate_dataset.py
│
├── backend/
│   ├── app.py                   ← Flask app
│   ├── requirements.txt
│   ├── .env
│   ├── .env.example
│   ├── README.md
│   └── models/                  ← Auto-generated on first run
│       ├── linear_regression.joblib
│       ├── random_forest.joblib
│       ├── xgboost.joblib
│       ├── scaler.joblib
│       └── model_info.json
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js               ← Main component
│   │   ├── App.css
│   │   └── index.js
│   ├── package.json
│   ├── .env
│   ├── .env.example
│   └── README.md
│
├── README.md                    ← Main documentation
└── GETTING_STARTED.md           ← This file
```

## 🚀 Next Steps After Deployment

1. **Monitor your application**
   - check error logs regularly
   - Monitor API response times

2. **Improve the model**
   - Collect real solar data
   - Retrain with larger datasets
   - Add more features

3. **Enhance the UI**
   - Add dark mode
   - Add real weather data integration
   - Add historical predictions

4. **Scale up**
   - Add database for prediction history
   - Implement caching
   - Add user authentication

## 📞 Support Resources

- Backend docs: `backend/README.md`
- Frontend docs: `frontend/README.md`
- Main docs: `README.md`
- API docs: See `/api/explain` endpoint

## ✅ Deployment Checklist

- [ ] Backend running test (hit /health endpoint)
- [ ] Frontend running test (load http://localhost:3000)
- [ ] Can make prediction from frontend
- [ ] Charts load correctly
- [ ] Backend .env configured for production
- [ ] Frontend .env configured with production backend URL
- [ ] Backend deployed to Render/Railway
- [ ] Backend URL noted
- [ ] Frontend .env.production updated with backend URL
- [ ] Frontend deployed to Vercel/Netlify
- [ ] Both frontend and backend URLs note down
- [ ] Test production URLs work together
- [ ] Monitor logs for errors

---

**Ready to deploy! 🚀**
