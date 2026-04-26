# Solar Power Prediction Frontend

React application for solar power prediction visualization and interaction.

## Quick Start

```bash
# Install dependencies
npm install

# Start development server
npm start

# App opens at http://localhost:3000
```

## Features

- Interactive input sliders for GHI, Temperature, and Hour
- Real-time power output predictions
- Auto-simulation mode for continuous predictions
- Multi-chart visualizations
- Model metrics table
- Educational tooltips
- Responsive mobile design

## Configuration

Create `.env` file:

```ini
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENV=development
```

## Available Scripts

- `npm start` - Run development server at http://localhost:3000
- `npm test` - Launch test runner in watch mode
- `npm run build` - Build optimized production bundle in `build/` directory

## Deployment

### Vercel

```bash
npm install -g vercel
vercel
```

### Netlify

```bash
npm run build
# Drag build/ folder to Netlify
```

---

**Built with React and Recharts**
