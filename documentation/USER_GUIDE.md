# VANET Detection System - User Guide

## Table of Contents
1. [Introduction](#introduction)
2. [Installation & Setup](#installation--setup)
3. [Interface Walkthrough](#interface-walkthrough)
   - [Phase 1: Login](#phase-1-login)
   - [Phase 2: Boot Sequence](#phase-2-boot-sequence)
   - [Phase 3: Main Dashboard](#phase-3-main-dashboard)
4. [Using the Features](#using-the-features)
   - [Traffic Topology Map](#traffic-topology-map)
   - [Simulating Attacks](#simulating-attacks)
   - [Adjusting Vehicle Density](#adjusting-vehicle-density)
5. [Troubleshooting](#troubleshooting)

---

## Introduction
Welcome to the **VANET Guardian System**. This tool allows you to visualize and simulate cybersecurity threats in a vehicular network. It uses a "Red vs Blue" team approach where you can monitor normal traffic (Green) and inject anomalous attack patterns (Red) to see how the detection system responds in real-time.

---

## Installation & Setup

Before running the dashboard, ensure you have both the Backend and Frontend running.

### Step 1: Start the Simulation Server (Backend)
1. Open a terminal.
2. Navigate to the server folder: `cd server`
3. Run the server: `python main.py`
   - *Success Message:* You should see `Uvicorn running on http://0.0.0.0:8000`.

### Step 2: Start the Dashboard (Frontend)
1. Open a **new** terminal window.
2. Navigate to the client folder: `cd client`
3. Start the application: `npm run dev`
4. Open your web browser and go to the link shown (usually `http://localhost:5173`).

---

## Interface Walkthrough

### Phase 1: Login
*   **What it is:** A secure access point to the system.
*   **Action:** Enter any Agent ID (or leave blank) and click **"INITIALIZE SYSTEM"**.
*   *Note: This is simulated security for the demo experience.*

### Phase 2: Boot Sequence
*   **What it is:** A cinematic loading screen that verifies system modules (Satellite Uplink, LSTM Weights, etc.).
*   **Action:** Wait for the progress bar to reach 100%. It will automatically transition to the dashboard.

### Phase 3: Main Dashboard
This is the command center, divided into three main areas:
1.  **Sidebar (Left):** Navigation and Control buttons.
2.  **Traffic Map (Center-Left):** Real-time visualization of vehicles.
3.  **Metrics (Right):** Live graphs and stats.

---

## Using the Features

### 🗺 Traffic Topology Map
*   **Location:** Large panel on the left.
*   **Green Dots:** Represent normal vehicles driving safely.
*   **Red Dots:** Represent detected anomalies (Hackers/Attackers).
*   **Hover:** Hover over any dot to see its exact ID, Position [X,Y], and Reconstruction Error (MSE).

### 🛡 Simulating Attacks
*   **Goal:** Demonstrate the system's ability to flag threats.
*   **How to Trigger:**
    1.  Locate the **Sidebar**.
    2.  Click the **Shield Icon** (Second/Third button).
    3.  **Observe:**
        - The dashboard header changes to **"⚠ SYSTEM UNDER ATTACK"**.
        - Nodes on the map turn **Red**.
        - The movement patterns become erratic.
        - The graph on the right spikes above the red threshold line.
    4.  Click the Shield icon again to stop the attack.

### ⚙ Adjusting Vehicle Density
*   **Goal:** Test the system performance with small or large swarms.
*   **How to Adjust:**
    1.  Click the **Settings (Gear) Icon** in the sidebar.
    2.  A panel will appear showing a slider.
    3.  Drag the slider from **10** (Sparse) up to **500** (Heavy Traffic).
    4.  **Observe:** The map immediately regenerates with the new number of vehicles.

---

## Troubleshooting

### "The Dashboard is blank!"
*   **Solution:** Refresh the page. Ensure `npm run dev` is still running in your terminal.

### "I don't see any cars moving."
*   **Solution:** The backend server might be down. Check your Python terminal. If it stopped, run `python main.py` again.

### "Recharts Error: width(-1)" in console.
*   **Solution:** This is a known issue with chart resizing on load. We have applied a fix, but if it persists, simply resize your browser window slightly to force a redraw.

### "Port 8000 is already in use."
*   **Solution:** You have an old instance of the server running. Close your terminal windows or use Task Manager to stop "python.exe", then try running `python main.py` again.
