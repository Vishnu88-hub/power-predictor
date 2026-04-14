# ☀️ Solar Power Prediction - Quick Reference

Fast guide to get the application running.

## 🚀 5-Minute Setup

### Terminal 1: Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

✅ Backend runs on http://localhost:5000

### Terminal 2: Frontend

```bash
cd frontend
npm install
npm start
```

✅ Frontend opens at http://localhost:3000 automatically

## 📊 Test the App

1. Open http://localhost:3000
2. Adjust sliders:
   - GHI: 0-1200 W/m²
   - Temperature: -10 to 50°C
   - Hour: 0-23
3. Click "Predict Power Output"
4. See results and charts

## 📁 Project Files

```
UE project/
├── dataset/
│   ├── solar_power_2017.csv (35K rows, auto-generated)
│   └── generate_dataset.py
├── backend/
│   ├── app.py (Flask server, ML models)
│   ├── requirements.txt
│   ├── .env (.env.example provided)
│   ├── README.md (detailed docs)
│   └── models/ (auto-generated)
├── frontend/
│   ├── src/App.js (React component)
│   ├── src/App.css (styling)
│   ├── package.json
│   ├── .env or .env.example
│   └── README.md
├── README.md (main documentation)
├── GETTING_STARTED.md (setup guide)
└── API_REFERENCE.md (API docs)
```

## 🔧 Configuration

### Backend (.env)

```ini
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
FRONT_END_URL=http://localhost:3000
```

### Frontend (.env)

```ini
REACT_APP_API_URL=http://localhost:5000/api
```

## 📡 API Quick Test

```bash
# Health check
curl http://localhost:5000/health

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"ghi": 600, "temperature": 25, "hour": 12}'

# Get model info
curl http://localhost:5000/api/models

# Learn solar physics
curl http://localhost:5000/api/explain
```

## 🐛 Common Issues

| Problem                  | Solution                                                              |
| ------------------------ | --------------------------------------------------------------------- |
| Port 5000 in use         | `lsof -i :5000; kill -9 <PID>`                                        |
| Can't connect to backend | Ensure backend is running on 5000                                     |
| Missing dependencies     | Run `pip install -r requirements.txt`                                 |
| "Module not found"       | Reinstall packages or use `pip install --upgrade -r requirements.txt` |
| Charts are blank         | Wait 10-20 seconds for data to load                                   |

## 📚 Documentation

- **Main Guide**: `README.md` - Complete overview
- **Setup Guide**: `GETTING_STARTED.md` - Installation & deployment
- **API Docs**: `API_REFERENCE.md` - API endpoints
- **Backend**: `backend/README.md` - Backend details
- **Frontend**: `frontend/README.md` - Frontend details

## 🚢 Deployment

### Backend (to Render or Railway)

1. Update `.env` with `FLASK_ENV=production`
2. Deploy directly or via GitHub

### Frontend (to Vercel or Netlify)

1. Update `.env.production` with production backend URL
2. Run `npm run build`
3. Deploy to Vercel/Netlify

See `GETTING_STARTED.md` for detailed steps.

## 💡 Features

✅ Three ML models (Linear Regression, Random Forest, XGBoost)
✅ Auto model selection by performance
✅ Real-time predictions with JSON API  
✅ Interactive React UI with charts
✅ Educational tooltips
✅ Auto-simulation mode
✅ Mobile responsive design
✅ Input validation
✅ CORS enabled
✅ Production-ready

## 🎯 Tips

1. **First run takes longer** - Models train automatically
2. **Charts take 10-20s** - Loading all visualization data
3. **Auto-simulation** - Click "Start Auto Simulation" for demos
4. **Best model** - Uses XGBoost by default
5. **All predictions** - Ensemble shows all three models

## 📞 Support

- Check error messages in browser console
- Review Flask server output
- Read the documentation files
- Test with API examples

## ✅ Checklist

- [ ] Clone/navigate to project
- [ ] Install backend dependencies: `pip install -r requirements.txt`
- [ ] Run Flask: `python backend/app.py`
- [ ] Install frontend dependencies: `npm install` in frontend/
- [ ] Run React: `npm start` in frontend/
- [ ] Open http://localhost:3000
- [ ] Make a test prediction
- [ ] See results!

---

**Built with ❤️ using React + Flask + scikit-learn**
