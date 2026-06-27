# VANET Anomaly Detection System

Real-time anomaly detection in Vehicular Ad-hoc Networks using LSTM-Autoencoder deep learning.

## Project Overview

A cybersecurity dashboard for detecting anomalies (position falsification, Sybil attacks, trajectory spoofing) in VANETs using unsupervised deep learning. Features a cyberpunk-themed interface with real-time vehicle monitoring and attack simulation.

## Features

- Real-time traffic visualization (up to 500 vehicles)
- LSTM-Autoencoder anomaly detection
- Attack simulation mode
- Live reconstruction error (MSE) monitoring
- Threshold-based threat detection (0.1114)

## Tech Stack

**Frontend:** React 19, Vite, Tailwind CSS v4, Framer Motion, Recharts
**Backend:** FastAPI, Uvicorn, TensorFlow, NumPy, Pandas
**Model:** LSTM-Autoencoder trained on VeReMi dataset

## Project Structure

```
project vanet/
├── backend/
│   ├── main.py                    # FastAPI server & simulation
│   ├── requirements.txt           # Python dependencies
│   └── vanet_anomaly_detector.h5  # Trained model
├── client/
│   ├── src/
│   │   ├── components/            # React components
│   │   ├── hooks/                 # useTrafficData hook
│   │   ├── App.jsx                # Main app
│   │   └── index.css              # Styles
│   ├── package.json               # Node dependencies
│   └── vite.config.js             # Vite config
├── documentation/
│   ├── USER_GUIDE.md
│   └── Viva_Defense_QA.md
├── run_project.bat                # One-click launcher
└── README.md
```

## Quick Start (Windows)

**Double-click `run_project.bat`** - This automatically:
1. Checks for Python and Node.js
2. Installs all dependencies
3. Starts backend (port 8000) and frontend (port 5173)
4. Opens browser to the dashboard

## Manual Setup

### Prerequisites
- Python 3.9+ (https://www.python.org/downloads/)
- Node.js 18+ (https://nodejs.org/)

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
cd client
npm install
npm run dev
```

### Access
- Dashboard: http://localhost:5173
- API Docs: http://localhost:8000/docs

## Usage

1. Click "Initialize System" on login screen
2. Monitor the Traffic Map (green = safe, red = anomaly)
3. Click Shield icon to simulate attacks
4. Use Settings to adjust vehicle density (10-500)

## Detection Logic

- **MSE < 0.1114**: Normal vehicle behavior
- **MSE > 0.1114**: Anomaly detected (attack flagged)

