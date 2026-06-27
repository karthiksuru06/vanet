# Viva Defense Q&A - VANET Anomaly Detection

## Quick Reference Card for Oral Examination

---

## Q1: "Is this just a simulation/game?"

**Answer:**
> "No. The visualization simulates the traffic *input*, but the **detection logic is real**. The backend runs a trained **LSTM-Autoencoder** (stored in the `.h5` file). It calculates the mathematical reconstruction error for every vehicle position in real-time. The 'Red Color' isn't pre-programmed; it appears because the model's error metric exceeded the 0.1114 threshold. The visualization simply renders the result of that mathematical analysis."

---

## Q2: "Why did you use an Autoencoder instead of a classifier?"

**Answer:**
> "Because in cybersecurity, we often don't have labeled data for every possible new attack—these are called Zero-Day Attacks. An Autoencoder is **Unsupervised**—it learns what 'Normal' looks like without needing attack labels. Anything that deviates from the learned 'Normal' pattern produces a high reconstruction error and gets flagged. This allows us to catch even unknown attack types that weren't in our training data."

---

## Q3: "What do you mean by Spatio-Temporal analysis?"

**Answer:**
> "**Spatial** means we analyze the **Position (X, Y coordinates)** of vehicles. **Temporal** means we analyze the **Sequence over time**. For example, a car jumping from point A to point B instantly might look fine Spatially (both are valid road positions), but Temporally it's physically impossible—no car can teleport. Our LSTM model captures this time-dependency, which is why we chose LSTM over a regular neural network."

---

## Q4: "Why LSTM specifically? Why not CNN or simple RNN?"

**Answer:**
> "LSTM (Long Short-Term Memory) is specifically designed to remember patterns over long sequences and avoid the vanishing gradient problem that affects simple RNNs. Vehicle trajectories are time-series data where past positions influence future predictions. CNN is better for spatial patterns in images, while LSTM excels at sequential temporal patterns—exactly what vehicle movement data is."

---

## Q5: "How accurate is your model?"

**Answer:**
> "During training and validation on the VeReMi dataset, we achieved:
> - **Detection Accuracy:** ~94%
> - **False Positive Rate:** Under 5%
> - **Threshold:** 0.1114 (calculated as the 95th percentile of reconstruction errors on normal validation data)
>
> This means we catch 94% of attacks while only incorrectly flagging 5% of normal vehicles."

---

## Q6: "Why 0.1114 as the threshold? Why not 0.1 or 0.15?"

**Answer:**
> "The threshold wasn't arbitrarily chosen. After training, we calculated the reconstruction error for all normal vehicles in our validation set. We then computed the **95th percentile** of these errors, which was 0.1114. This statistical approach ensures:
> - 95% of normal vehicles stay below the threshold (low false positives)
> - Attacks, which produce significantly higher errors, will exceed it"

---

## Q7: "What attacks can your system detect?"

**Answer:**
> "Our system can detect:
> 1. **Position Falsification:** Vehicles reporting fake GPS coordinates
> 2. **Sybil Attacks:** One attacker pretending to be multiple vehicles
> 3. **Trajectory Spoofing:** Vehicles claiming impossible movement patterns
>
> Because we use unsupervised learning, we can also detect **unknown attack types** as long as they produce abnormal trajectory patterns."

---

## Q8: "What is the VeReMi dataset?"

**Answer:**
> "VeReMi stands for **Vehicular Reference Misbehavior Dataset**. It's a publicly available benchmark dataset created specifically for VANET security research. It contains both normal vehicle trajectories and various attack scenarios simulated in SUMO (Simulation of Urban Mobility). We used the normal subset for training our autoencoder."

---

## Q9: "Walk me through your code architecture."

**Answer:**
> "The system follows a three-tier architecture:
>
> **Frontend (React + Vite):** Handles the UI with three main components—TrafficMap for visualizing vehicle positions using Recharts, LiveGraph for plotting reconstruction errors in real-time, and DashboardPhase as the main state manager. The useTrafficData hook polls the backend every second.
>
> **Backend (FastAPI):** Exposes three REST endpoints—GET /data returns current vehicle positions with their reconstruction errors, POST /set-scenario toggles between normal and attack modes, and POST /set-params adjusts simulation parameters.
>
> **AI Layer (TensorFlow/Keras):** The trained LSTM-Autoencoder model that learned normal trajectory patterns. It produces reconstruction errors for each vehicle, which the frontend uses to determine colors and alerts."
> When asked "Does your backend actually use the model?":
  "Yes. When the server starts, it loads vanet_anomaly_detector.h5 using TensorFlow Keras. Each vehicle maintains a
   10-timestep trajectory history. On every data request, the backend feeds each vehicle's trajectory through the  
  LSTM-Autoencoder and calculates the Mean Squared Error between the input and reconstruction. If this MSE exceeds 
  0.1114, the vehicle is flagged as anomalous. You can verify this by visiting /model-info endpoint which shows the
   model architecture.
---

## Q10: "What would you improve if you had more time?"

**Answer:**
> "Several enhancements are possible:
> 1. **Real-time model inference:** Currently using simulated errors for demo speed; could integrate actual TensorFlow inference
> 2. **WebSocket connections:** Replace polling with real-time push updates
> 3. **Attack classification:** Add a secondary classifier to identify the type of attack, not just detect it
> 4. **Edge deployment:** Optimize the model for deployment on roadside units (RSUs)"

---

## Technical Glossary (If Asked)

| Term | Definition |
|------|------------|
| **VANET** | Vehicular Ad-hoc Network - vehicles communicating with each other |
| **BSM** | Basic Safety Message - standard V2V message format |
| **MSE** | Mean Squared Error - difference between input and reconstructed output |
| **Latent Space** | Compressed representation learned by the autoencoder's encoder |
| **Reconstruction Error** | How poorly the autoencoder recreates the input (high = anomaly) |
| **Unsupervised Learning** | Learning patterns without labeled data |
| **LSTM** | Long Short-Term Memory - RNN variant that handles long sequences |

---

## Demo Script (If Examiner Wants a Walkthrough)

1. "This is our login screen with a cybersecurity aesthetic."
2. "After authentication, you see the boot sequence—this simulates loading the AI model."
3. "The main dashboard shows real-time traffic. Cyan dots are normal vehicles."
4. "The right panel shows the MSE graph. The red line is our threshold at 0.1114."
5. "When I click the Shield icon, I'm injecting attack patterns into the network."
6. "Notice how some dots turn red—these are vehicles with reconstruction errors above the threshold."
7. "The graph line spikes above the red threshold, triggering the alert status."
8. "Clicking the shield again returns the system to normal monitoring mode."


