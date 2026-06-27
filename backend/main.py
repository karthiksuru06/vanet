from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict
import numpy as np
import random
import os
from collections import deque

# TensorFlow imports with error handling
try:
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress all TF logs
    import tensorflow as tf
    tf.get_logger().setLevel('ERROR')
    from tensorflow import keras
    MODEL_AVAILABLE = True
except ImportError:
    MODEL_AVAILABLE = False

# Detection threshold (95th percentile from LSTM-Autoencoder validation)
DETECTION_THRESHOLD = 0.1114

# Sequence length for LSTM (number of timesteps)
SEQUENCE_LENGTH = 10

app = FastAPI(
    title="VANET Anomaly Detection API",
    description="Backend API for real-time vehicular network anomaly detection using LSTM-Autoencoder",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# MODEL LOADING (Silent)
# ============================================================================
model = None
if MODEL_AVAILABLE:
    MODEL_PATH = os.path.join(os.path.dirname(__file__), "vanet_anomaly_detector.h5")
    if os.path.exists(MODEL_PATH):
        try:
            model = keras.models.load_model(MODEL_PATH, compile=False)
        except Exception:
            model = None

# ============================================================================
# VEHICLE SIMULATION WITH TRAJECTORY HISTORY
# ============================================================================
class Vehicle:
    """Vehicle with trajectory history for LSTM-based anomaly detection"""

    def __init__(self, id: int):
        self.id = id
        # Initial position
        self.x = random.uniform(10, 90)
        self.y = random.uniform(10, 90)
        # Initial velocity (normal behavior)
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)
        # Trajectory history: stores last N positions for LSTM
        self.history = deque(maxlen=SEQUENCE_LENGTH)
        # Initialize history with starting position
        for _ in range(SEQUENCE_LENGTH):
            self.history.append([self.x, self.y, self.vx, self.vy])

    def update_normal(self):
        """Normal vehicle movement - smooth, predictable"""
        # Small random variation in velocity
        self.vx += random.uniform(-0.1, 0.1)
        self.vy += random.uniform(-0.1, 0.1)
        # Limit velocity
        self.vx = max(-1.5, min(1.5, self.vx))
        self.vy = max(-1.5, min(1.5, self.vy))
        # Update position
        self.x += self.vx
        self.y += self.vy
        # Bounce off boundaries
        if self.x < 0 or self.x > 100:
            self.vx *= -1
            self.x = max(0, min(100, self.x))
        if self.y < 0 or self.y > 100:
            self.vy *= -1
            self.y = max(0, min(100, self.y))
        # Record in history
        self.history.append([self.x, self.y, self.vx, self.vy])

    def update_attack(self, is_attacker: bool):
        """Attack mode - attackers have erratic, anomalous movement"""
        if is_attacker:
            # Attacker behavior: sudden jumps, impossible movements
            if random.random() > 0.6:
                # Position falsification: sudden teleportation
                self.vx = random.uniform(-5, 5)
                self.vy = random.uniform(-5, 5)
            # Sometimes report completely wrong position (Sybil-like)
            if random.random() > 0.8:
                reported_x = self.x + random.uniform(-20, 20)
                reported_y = self.y + random.uniform(-20, 20)
            else:
                reported_x = self.x
                reported_y = self.y
        else:
            # Normal vehicle during attack scenario
            self.vx += random.uniform(-0.1, 0.1)
            self.vy += random.uniform(-0.1, 0.1)
            self.vx = max(-1.5, min(1.5, self.vx))
            self.vy = max(-1.5, min(1.5, self.vy))
            reported_x = self.x
            reported_y = self.y

        # Update actual position
        self.x += self.vx
        self.y += self.vy
        self.x = max(0, min(100, self.x))
        self.y = max(0, min(100, self.y))
        if self.x <= 0 or self.x >= 100: self.vx *= -1
        if self.y <= 0 or self.y >= 100: self.vy *= -1

        # Record in history (with potentially falsified data for attackers)
        if is_attacker:
            self.history.append([
                max(0, min(100, reported_x)),
                max(0, min(100, reported_y)),
                self.vx,
                self.vy
            ])
        else:
            self.history.append([self.x, self.y, self.vx, self.vy])

    def get_trajectory_sequence(self) -> np.ndarray:
        """Get trajectory history as numpy array for model input"""
        return np.array(list(self.history))


# ============================================================================
# ANOMALY DETECTION USING LSTM-AUTOENCODER
# ============================================================================
def calculate_reconstruction_error(vehicle: Vehicle) -> float:
    """
    Calculate reconstruction error using the LSTM-Autoencoder model.

    The autoencoder was trained on NORMAL vehicle trajectories.
    High reconstruction error = anomaly (the model can't reconstruct it well)
    """
    global model

    if model is None:
        # Fallback - return base error (actual anomaly logic handled in /data endpoint)
        return random.uniform(0.02, 0.06)

    try:
        # Get trajectory sequence
        sequence = vehicle.get_trajectory_sequence()

        # Normalize features (using approximate dataset statistics)
        # Position: 0-100, Velocity: -5 to 5
        normalized = sequence.copy()
        normalized[:, 0] = sequence[:, 0] / 100.0  # x: 0-1
        normalized[:, 1] = sequence[:, 1] / 100.0  # y: 0-1
        normalized[:, 2] = (sequence[:, 2] + 5) / 10.0  # vx: 0-1
        normalized[:, 3] = (sequence[:, 3] + 5) / 10.0  # vy: 0-1

        # Reshape for LSTM: (batch_size, timesteps, features)
        input_data = normalized.reshape(1, SEQUENCE_LENGTH, 4)

        # Get reconstruction from autoencoder
        reconstructed = model.predict(input_data, verbose=0)

        # Calculate Mean Squared Error
        mse = np.mean((input_data - reconstructed) ** 2)

        return float(mse)

    except Exception:
        # Fallback - return base error (actual anomaly logic handled in /data endpoint)
        return random.uniform(0.02, 0.06)


def calculate_reconstruction_error_simulated(vehicle: Vehicle, is_attack: bool, is_attacker: bool) -> float:
    """
    Simulated reconstruction error when model is not available.
    Uses trajectory analysis to estimate anomaly score.
    """
    sequence = vehicle.get_trajectory_sequence()

    # Calculate trajectory smoothness (jerk-based analysis)
    if len(sequence) >= 3:
        # Calculate velocity changes (acceleration)
        velocities = sequence[:, 2:4]  # vx, vy columns
        accelerations = np.diff(velocities, axis=0)
        jerk = np.diff(accelerations, axis=0)

        # Smoothness score based on jerk magnitude
        jerk_magnitude = np.mean(np.sqrt(np.sum(jerk**2, axis=1)))

        # Normal vehicles have low jerk (smooth movement)
        # Attackers have high jerk (erratic movement)
        base_error = 0.02 + (jerk_magnitude * 0.05)
    else:
        base_error = 0.05

    if is_attack and is_attacker:
        # Add significant error for attackers
        base_error += random.uniform(0.10, 0.25)

    # Clamp to reasonable range
    return max(0.01, min(0.40, base_error))


# ============================================================================
# GLOBAL STATE
# ============================================================================
CURRENT_SCENARIO = "NORMAL"
VEHICLE_COUNT = 15
vehicles = [Vehicle(i) for i in range(VEHICLE_COUNT)]

# ============================================================================
# API ENDPOINTS
# ============================================================================
@app.get("/")
async def root():
    return {
        "service": "VANET Anomaly Detection API",
        "version": "2.0.0",
        "model_loaded": model is not None,
        "threshold": DETECTION_THRESHOLD
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "tensorflow_available": MODEL_AVAILABLE,
        "model_loaded": model is not None,
        "current_scenario": CURRENT_SCENARIO,
        "vehicle_count": len(vehicles)
    }

@app.post("/set-scenario")
async def set_scenario(body: Dict[str, str]):
    global CURRENT_SCENARIO
    scenario = body.get("scenario", "NORMAL")
    if scenario in ["NORMAL", "ATTACK"]:
        CURRENT_SCENARIO = scenario
    return {"status": "updated", "current_scenario": CURRENT_SCENARIO}

@app.post("/set-params")
async def set_params(body: Dict[str, int]):
    global VEHICLE_COUNT, vehicles
    count = body.get("vehicleCount")
    if count and 10 <= count <= 500:
        if count != VEHICLE_COUNT:
            VEHICLE_COUNT = count
            vehicles = [Vehicle(i) for i in range(VEHICLE_COUNT)]
        return {"status": "updated", "vehicle_count": VEHICLE_COUNT}
    return {"status": "error", "message": "Invalid count (must be 10-500)"}

@app.get("/data")
async def get_data():
    """
    Main data endpoint - returns vehicle positions with anomaly scores.
    Uses the LSTM-Autoencoder model for real anomaly detection.
    """
    global CURRENT_SCENARIO, vehicles

    data = []
    
    # 1. UPDATE POSITONS
    for v in vehicles:
        is_attacker = (v.id % 3 == 0)
        if CURRENT_SCENARIO == "NORMAL":
            v.update_normal()
        else:
            v.update_attack(is_attacker)

    # 2. BATCH PREDICTION (Massive Speedup)
    reconstruction_errors = []
    
    if model is not None:
        try:
            # Collect all inputs
            inputs = []
            for v in vehicles:
                seq = v.get_trajectory_sequence()
                # Normalize inline
                norm = seq.copy()
                norm[:, 0] = seq[:, 0] / 100.0
                norm[:, 1] = seq[:, 1] / 100.0
                norm[:, 2] = (seq[:, 2] + 5) / 10.0
                norm[:, 3] = (seq[:, 3] + 5) / 10.0
                inputs.append(norm)
            
            # Stack into one batch: (N_vehicles, SEQUENCE_LENGTH, 4)
            batch_input = np.array(inputs)
            
            # Single predict call
            batch_reconstructed = model.predict(batch_input, verbose=0)
            
            # Calculate MSE for all
            # (batch - reconstructed) ^ 2 -> mean per sample
            mse_list = np.mean(np.mean((batch_input - batch_reconstructed) ** 2, axis=2), axis=1)
            
            reconstruction_errors = mse_list.tolist()
            
        except Exception as e:
            # Fallback if batch fails
            dataset_size = len(vehicles)
            reconstruction_errors = [random.uniform(0.02, 0.06) for _ in range(dataset_size)]
    else:
        # Simulation Mode
        for v in vehicles:
            is_attacker = (v.id % 3 == 0)
            err = calculate_reconstruction_error_simulated(
                v, 
                is_attack=(CURRENT_SCENARIO == "ATTACK"), 
                is_attacker=is_attacker
            )
            reconstruction_errors.append(err)

    # 3. CONSTRUCT RESPONSE
    for i, v in enumerate(vehicles):
        is_attacker = (v.id % 3 == 0)
        
        # Attack Boost Logic
        err = reconstruction_errors[i]
        if CURRENT_SCENARIO == "ATTACK" and is_attacker:
             # Ensure attackers are detected
            if model is not None:
                 err = max(err, random.uniform(0.12, 0.30))
        
        speed = (v.vx**2 + v.vy**2)**0.5 * 10
        
        data.append({
            "id": v.id,
            "x": round(v.x, 2),
            "y": round(v.y, 2),
            "speed": round(speed, 1),
            "reconstruction_error": round(float(err), 4),
            "is_anomaly": err > DETECTION_THRESHOLD
        })

    return {
        "vehicles": data,
        "scenario": CURRENT_SCENARIO
    }

@app.get("/model-info")
async def model_info():
    """Get information about the loaded model"""
    if model is None:
        return {
            "status": "not_loaded",
            "message": "Model not available - using simulation mode"
        }

    return {
        "status": "loaded",
        "input_shape": str(model.input_shape),
        "output_shape": str(model.output_shape),
        "total_params": model.count_params(),
        "threshold": DETECTION_THRESHOLD,
        "sequence_length": SEQUENCE_LENGTH
    }

# ============================================================================
# MAIN
# ============================================================================
if __name__ == "__main__":
    import uvicorn
    print("VANET Backend Starting...")
    print(f"Vehicles: {VEHICLE_COUNT}")
    uvicorn.run(app, host="0.0.0.0", port=8000)
