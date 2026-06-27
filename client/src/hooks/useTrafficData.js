import { useState, useEffect, useCallback } from 'react';

const THRESHOLD = 0.1114;
const API_URL = "http://localhost:8000";

export const useTrafficData = () => {
    const [metrics, setMetrics] = useState([]);
    const [nodes, setNodes] = useState([]);
    const [isAttack, setIsAttack] = useState(false);

    // Poll backend for data
    useEffect(() => {
        const fetchData = async () => {
            try {
                const response = await fetch(`${API_URL}/data`);
                const data = await response.json();
                
                // Handle new response structure
                const vehicleData = data.vehicles || data; // Fallback for safety
                const serverScenario = data.scenario;

                // Update Nodes
                setNodes(vehicleData);
                
                // Sync Attack State with Server
                if (serverScenario) {
                    setIsAttack(serverScenario === 'ATTACK');
                }

                // Update Metrics (Aggregated for graph)
                const maxMse = vehicleData.length > 0 ? Math.max(...vehicleData.map(v => v.reconstruction_error)) : 0;
                const now = new Date().toLocaleTimeString('en-US', { hour12: false });

                setMetrics(prev => {
                    const newData = [...prev, { time: now, mse: maxMse }];
                    if (newData.length > 20) newData.shift();
                    return newData;
                });

            } catch {
                // Silently handle fetch errors - backend may be restarting
            }
        };

        const interval = setInterval(fetchData, 200); // Poll every 200ms for smooth animation
        return () => clearInterval(interval);
    }, []);

    const toggleAttack = useCallback(() => {
        setIsAttack(prev => {
            const newState = !prev;
            // Fire API call in background
            fetch(`${API_URL}/set-scenario`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ scenario: newState ? 'ATTACK' : 'NORMAL' }),
            }).catch(() => {});
            return newState;
        });
    }, []);

    const updateVehicleCount = useCallback((count) => {
        // Fire API call in background (don't wait)
        fetch(`${API_URL}/set-params`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ vehicleCount: count })
        }).catch(() => {});
    }, []);

    return { metrics, nodes, isAttack, toggleAttack, updateVehicleCount, THRESHOLD };
};
