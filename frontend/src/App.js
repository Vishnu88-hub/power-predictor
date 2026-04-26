import React, { useState, useEffect } from "react";
import axios from "axios";
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  ScatterChart,
  Scatter,
} from "recharts";
import "./App.css";

const BASE_URL = "http://localhost:5000/api";

function App() {
  // State for input values
  const [ghi, setGhi] = useState(500);
  const [temperature, setTemperature] = useState(25);
  const [hour, setHour] = useState(12);

  // State for predictions and results
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [modelMetrics, setModelMetrics] = useState(null);

  // State for visualizations and simulation
  const [hourlyData, setHourlyData] = useState([]);
  const [ghiData, setGhiData] = useState([]);
  const [modelComparison, setModelComparison] = useState([]);
  const [autoSimulate, setAutoSimulate] = useState(false);

  // Initialize
  useEffect(() => {
    fetchModelMetrics();
    generateVisualizationData();
  }, []);

  // Auto-simulate predictions
  useEffect(() => {
    if (!autoSimulate) return;

    const interval = setInterval(() => {
      makePrediction();
    }, 2000);

    return () => clearInterval(interval);
  }, [ghi, temperature, hour, autoSimulate]);

  // Fetch model metrics
  const fetchModelMetrics = async () => {
    try {
      const response = await axios.get(`${BASE_URL}/models`);
      setModelMetrics(response.data);
    } catch (err) {
      console.error("Failed to fetch model metrics:", err);
    }
  };

  // Generate visualization data
  const generateVisualizationData = async () => {
    try {
      // Power vs Hour (throughout the day)
      const hourData = [];
      for (let h = 0; h < 24; h++) {
        try {
          const res = await axios.post(`${BASE_URL}/predict`, {
            ghi: Math.max(
              0,
              800 * Math.sin((Math.PI * (h - 6)) / 12) + Math.random() * 50,
            ),
            temperature: 20 + 10 * Math.sin((Math.PI * h) / 12),
            hour: h,
          });
          hourData.push({
            hour: h,
            power: Math.round(res.data.predictions.ensemble["XGBoost"] || 0),
          });
        } catch (err) {
          hourData.push({ hour: h, power: 0 });
        }
      }
      setHourlyData(hourData);

      // Power vs GHI (at fixed temp and hour)
      const ghiDataLocal = [];
      for (let g = 0; g <= 1200; g += 100) {
        try {
          const res = await axios.post(`${BASE_URL}/predict`, {
            ghi: g,
            temperature: 25,
            hour: 12,
          });
          ghiDataLocal.push({
            ghi: g,
            power: Math.round(res.data.predictions.ensemble["XGBoost"] || 0),
          });
        } catch (err) {
          ghiDataLocal.push({ ghi: g, power: 0 });
        }
      }
      setGhiData(ghiDataLocal);
    } catch (err) {
      console.error("Error generating visualization data:", err);
    }
  };

  // Make prediction
  const makePrediction = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await axios.post(`${BASE_URL}/predict`, {
        ghi: parseFloat(ghi),
        temperature: parseFloat(temperature),
        hour: parseInt(hour),
      });

      if (response.data.success) {
        setPrediction(response.data);

        // Generate model comparison data
        const comparison = Object.entries(
          response.data.predictions.ensemble,
        ).map(([model, power]) => ({
          model: formatModelName(model),
          power: Math.round(power),
        }));
        setModelComparison(comparison);
      } else {
        setError(response.data.error);
      }
    } catch (err) {
      setError(err.response?.data?.error || "Failed to fetch prediction");
    } finally {
      setLoading(false);
    }
  };

  const formatModelName = (name) => {
    return name
      .split("_")
      .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
      .join(" ");
  };

  const handlePredictClick = () => {
    makePrediction();
  };

  const handleSimulateToggle = () => {
    setAutoSimulate(!autoSimulate);
  };

  const hourlyIncrement = () => {
    setHour((prev) => (prev + 1) % 24);
    if (ghi > 100) {
      setGhi((prev) => Math.max(0, prev - 50));
    }
  };

  const handleTemperatureChange = (newTemp) => {
    setTemperature(Math.max(-10, Math.min(50, newTemp)));
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="app-header">
        <h1>Solar Power Prediction</h1>
        <p>AI-Powered Solar Energy Output Forecast</p>
      </header>

      <div className="app-container">
        {/* Left Panel: Input & Results */}
        <div className="left-panel">
          <div className="section">
            <h2>Inputs</h2>
            <div className="input-group">
              <label>
                Global Horizontal Irradiance (GHI)
                <span className="unit"> W/m²</span>
              </label>
              <input
                type="range"
                min="0"
                max="1200"
                step="10"
                value={ghi}
                onChange={(e) => setGhi(parseFloat(e.target.value))}
                className="slider"
              />
              <input
                type="number"
                min="0"
                max="1200"
                value={ghi}
                onChange={(e) => setGhi(parseFloat(e.target.value) || 0)}
                className="input-field"
              />
              <div className="range-labels">
                <span>0</span>
                <span>600</span>
                <span>1200</span>
              </div>
            </div>

            <div className="input-group">
              <label>
                Temperature <span className="unit">°C</span>
              </label>
              <input
                type="range"
                min="-10"
                max="50"
                step="1"
                value={temperature}
                onChange={(e) =>
                  handleTemperatureChange(parseFloat(e.target.value))
                }
                className="slider"
              />
              <input
                type="number"
                min="-10"
                max="50"
                value={temperature}
                onChange={(e) =>
                  handleTemperatureChange(parseFloat(e.target.value) || 0)
                }
                className="input-field"
              />
              <div className="range-labels">
                <span>-10</span>
                <span>20</span>
                <span>50</span>
              </div>
            </div>

            <div className="input-group">
              <label>Hour of Day</label>
              <select
                value={hour}
                onChange={(e) => setHour(parseInt(e.target.value))}
                className="input-field"
              >
                {Array.from({ length: 24 }, (_, i) => (
                  <option key={i} value={i}>
                    {String(i).padStart(2, "0")}:00{" "}
                    {i < 12 ? "AM" : i === 12 ? "PM" : "PM"}
                  </option>
                ))}
              </select>
            </div>

            <div className="button-group">
              <button
                onClick={handlePredictClick}
                disabled={loading}
                className="btn btn-primary"
              >
                {loading ? "Predicting..." : "Predict Power Output"}
              </button>
              <button
                onClick={handleSimulateToggle}
                className={`btn ${autoSimulate ? "btn-danger" : "btn-secondary"}`}
              >
                {autoSimulate ? "Stop Simulation" : "Start Auto Simulation"}
              </button>
            </div>

            {autoSimulate && (
              <button onClick={hourlyIncrement} className="btn btn-small">
                Next Hour
              </button>
            )}

            {error && <div className="error-message">{error}</div>}

            {/* Results */}
            {prediction && (
              <div className="section results-section">
                <h2>Prediction Results</h2>
                <div className="result-card best-model">
                  <h3>Best Model: {prediction.predictions.best_model.model}</h3>
                  <div className="power-display">
                    <div className="power-value">
                      {prediction.predictions.best_model.power_watts}
                    </div>
                    <div className="power-unit">Watts</div>
                  </div>
                  <div className="power-info">
                    <p>
                      ≈ {prediction.predictions.best_model.power_kwh_per_day}{" "}
                      kWh/day
                    </p>
                  </div>
                </div>

                <div className="explanation">{prediction.explanation}</div>
              </div>
            )}
          </div>

          {/* Solar Physics Education */}
          <div className="section education-section">
            <h3>How Solar Panels Work</h3>
            <div className="education-box">
              <h4>💡 Key Factors:</h4>
              <ul>
                <li>
                  <strong>GHI (Sunlight Intensity):</strong> More sun = more
                  power output
                </li>
                <li>
                  <strong>Temperature Impact:</strong> High temp reduces
                  efficiency (~0.45%/°C)
                </li>
                <li>
                  <strong>Time of Day:</strong> Peak production 11 AM - 3 PM
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* Right Panel: Visualizations */}
        <div className="right-panel">
          {/* Model Comparison */}
          {modelComparison.length > 0 && (
            <div className="section chart-section">
              <h2>Model Comparison</h2>
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={modelComparison}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="model" />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="power" fill="#8884d8" radius={[8, 8, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          )}

          {/* Power vs Hour */}
          {hourlyData.length > 0 && (
            <div className="section chart-section">
              <h2>Power Output by Hour</h2>
              <ResponsiveContainer width="100%" height={250}>
                <LineChart data={hourlyData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis
                    dataKey="hour"
                    label={{
                      value: "Hour of Day",
                      position: "insideBottom",
                      offset: -5,
                    }}
                  />
                  <YAxis
                    label={{
                      value: "Power (W)",
                      angle: -90,
                      position: "insideLeft",
                    }}
                  />
                  <Tooltip />
                  <Line
                    type="monotone"
                    dataKey="power"
                    stroke="#ffb300"
                    dot={false}
                    strokeWidth={2}
                    name="Power (W)"
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
          )}

          {/* Power vs GHI */}
          {ghiData.length > 0 && (
            <div className="section chart-section">
              <h2>Power Output vs GHI</h2>
              <ResponsiveContainer width="100%" height={250}>
                <LineChart data={ghiData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis
                    dataKey="ghi"
                    label={{
                      value: "GHI (W/m²)",
                      position: "insideBottom",
                      offset: -5,
                    }}
                  />
                  <YAxis
                    label={{
                      value: "Power (W)",
                      angle: -90,
                      position: "insideLeft",
                    }}
                  />
                  <Tooltip />
                  <Line
                    type="monotone"
                    dataKey="power"
                    stroke="#ff6b6b"
                    dot={false}
                    strokeWidth={2}
                    isAnimationActive={false}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
          )}

          {/* Model Metrics */}
          {modelMetrics && (
            <div className="section metrics-section">
              <h2>Model Performance</h2>
              <div className="metrics-table">
                <table>
                  <thead>
                    <tr>
                      <th>Model</th>
                      <th>R² Score</th>
                      <th>MAE (W)</th>
                    </tr>
                  </thead>
                  <tbody>
                    {Object.entries(modelMetrics.metrics).map(
                      ([model, metrics]) => (
                        <tr key={model}>
                          <td>{model}</td>
                          <td>{metrics.R2.toFixed(4)}</td>
                          <td>{Math.round(metrics.MAE)}</td>
                        </tr>
                      ),
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Footer */}
      <footer className="app-footer">
        <p>
          Solar Power Prediction System | Backend: {BASE_URL.split("/")[2]} |
          React.js + Python Flask + Machine Learning
        </p>
      </footer>
    </div>
  );
}

export default App;
