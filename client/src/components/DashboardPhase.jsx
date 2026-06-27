import React, { useState, useEffect, useRef, useCallback } from 'react';
import { Shield, Settings, Activity } from 'lucide-react';
import TrafficMap from './TrafficMap';
import LiveGraph from './LiveGraph';
import { useTrafficData } from '../hooks/useTrafficData';

export default function DashboardPhase() {
    // 1. ALL HOOKS FIRST
    const { metrics, nodes, isAttack, toggleAttack, updateVehicleCount, THRESHOLD } = useTrafficData();
    const [vehicleCount, setVehicleCount] = useState(15);
    const [showSettings, setShowSettings] = useState(false);
    const [showMap, setShowMap] = useState(true);
    const debounceTimer = useRef(null);

    // Sync isAttack check
    const currentMSE = metrics.length > 0 ? metrics[metrics.length - 1].mse : 0;
    const isAlert = currentMSE > THRESHOLD;

    // 2. LOGIC
    const handleInjectAttack = () => {
        toggleAttack();
    };

    // Debounced vehicle count change - only sends API call after user stops dragging
    const handleVehicleCountChange = useCallback((val) => {
        setVehicleCount(val);
        // Clear previous timer
        if (debounceTimer.current) {
            clearTimeout(debounceTimer.current);
        }
        // Set new timer - only update backend after 300ms of no changes
        debounceTimer.current = setTimeout(() => {
            updateVehicleCount(val);
        }, 300);
    }, [updateVehicleCount]);

    // Cleanup timer on unmount
    useEffect(() => {
        return () => {
            if (debounceTimer.current) {
                clearTimeout(debounceTimer.current);
            }
        };
    }, []);

    // 3. RENDER
    return (
        <div className="flex h-screen w-full bg-slate-950 text-white overflow-hidden font-sans">

            {/* Sidebar - Fixed Width */}
            <aside className="w-[80px] bg-slate-900 border-r border-slate-800 flex flex-col items-center py-6 gap-6 z-20 shadow-xl overflow-y-auto">
                <div className="p-3 bg-cyan-900/20 rounded-xl mb-4">
                    <Activity className="w-6 h-6 text-cyan-400" />
                </div>

                {/* Map Toggle Button */}
                <button
                    onClick={() => setShowMap(!showMap)}
                    className={`p-3 rounded-xl transition-all duration-200 transform
                        ${showMap
                            ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/50 shadow-[0_0_10px_rgba(6,182,212,0.3)]'
                            : 'text-slate-500 border border-transparent hover:text-cyan-400 hover:bg-slate-800 hover:scale-105'
                        }`}
                    title="Toggle Map"
                >
                    <div className="w-6 h-6 flex items-center justify-center font-bold">M</div>
                </button>

                {/* Attack Toggle Button */}
                <button
                    onClick={handleInjectAttack}
                    className={`p-3 rounded-xl transition-all duration-200 transform
                        ${isAttack
                            ? 'bg-red-500/20 text-red-400 border border-red-500/50 shadow-[0_0_15px_rgba(239,68,68,0.4)] animate-pulse'
                            : 'text-slate-500 border border-transparent hover:text-red-400 hover:bg-slate-800 hover:scale-105'
                        }`}
                    title={isAttack ? "Stop Attack" : "Inject Attack"}
                >
                    <Shield className="w-6 h-6" />
                </button>

                {/* Settings Toggle Button */}
                <button
                    onClick={() => setShowSettings(!showSettings)}
                    className={`p-3 rounded-xl transition-all duration-200 transform
                        ${showSettings
                            ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/50 shadow-[0_0_10px_rgba(6,182,212,0.3)]'
                            : 'text-slate-500 border border-transparent hover:text-cyan-400 hover:bg-slate-800 hover:scale-105'
                        }`}
                    title="Settings"
                >
                    <Settings className="w-6 h-6" />
                </button>
            </aside>

            {/* MAIN CONTENT - Flex Grow to fill space */}
            <main className="flex-1 p-6 overflow-y-auto relative bg-cyber-dark">
                {/* Header */}
                <header className="mb-6 flex justify-between items-center bg-slate-900/50 p-4 rounded-xl border border-slate-800 backdrop-blur">
                    <h1 className="text-xl md:text-2xl font-bold tracking-wider">VANET Guardian System</h1>
                    <div className="flex items-center gap-4">
                        <span className={`px-4 py-1.5 rounded-full text-xs font-mono font-bold border flex items-center gap-2 ${isAlert ? 'bg-red-900/20 text-red-400 border-red-500' : 'bg-emerald-900/20 text-emerald-400 border-emerald-500'}`}>
                            <div className={`w-2 h-2 rounded-full ${isAlert ? 'bg-red-500 animate-ping' : 'bg-emerald-500'}`}></div>
                            {isAlert ? '⚠ SYSTEM UNDER ATTACK' : '✔ SYSTEM SECURE'}
                        </span>
                    </div>
                </header>

                {/* Settings Panel (Conditional) */}
                {showSettings && (
                    <div className="absolute top-24 left-20 bg-slate-900 p-6 rounded-xl border border-slate-700 shadow-2xl z-50 w-72 backdrop-blur-xl">
                        <h3 className="text-sm font-bold mb-4 text-cyan-400 uppercase tracking-widest">Simulation Settings</h3>

                        <div className="mb-4">
                            <label className="text-xs text-slate-400 flex justify-between mb-2">
                                <span>Vehicle Density</span>
                                <span className="font-mono text-white">{vehicleCount} Units</span>
                            </label>
                            <input
                                type="range"
                                min="10"
                                max="500"
                                value={vehicleCount}
                                onChange={(e) => handleVehicleCountChange(Number(e.target.value))}
                                className="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-500"
                            />
                        </div>

                        <div className="text-[10px] text-slate-500 mt-4 leading-relaxed">
                            Adjusting density will regenerate traffic topology immediately.
                        </div>
                    </div>
                )}

                {/* Dashboard Grid */}
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 h-[calc(100vh-140px)] min-h-[500px]">

                    {/* Left: Traffic Map (Takes 2 Cols) */}
                    <div className={`lg:col-span-2 bg-slate-950/50 rounded-2xl border border-slate-800 p-4 flex flex-col transition-all duration-300 ${showMap ? 'opacity-100 scale-100' : 'opacity-50 scale-95 blur-sm'}`}>
                        <h2 className="text-sm font-semibold mb-4 text-slate-400 flex items-center gap-2">
                            Live Traffic Topology
                            <span className="text-xs font-normal text-slate-600 bg-slate-900 px-2 rounded-full border border-slate-800">REAL-TIME</span>
                        </h2>
                        <div className="flex-1 w-full min-h-[300px] relative rounded-lg overflow-hidden bg-slate-900/50 border border-slate-800/50">
                            <TrafficMap nodes={nodes} threshold={THRESHOLD} isAttack={isAttack} />
                        </div>
                    </div>

                    {/* Right: Metrics & Graph */}
                    <div className="space-y-6 flex flex-col">

                        {/* Metric Cards Row */}
                        <div className="grid grid-cols-2 gap-4 h-[120px]">
                            <div className="bg-slate-900/40 border border-slate-800 rounded-xl p-4 flex flex-col justify-center">
                                <span className="text-xs text-slate-500 uppercase">Active Nodes</span>
                                <span className="text-2xl font-bold text-white mt-1">{nodes.length}</span>
                            </div>
                            <div className="bg-slate-900/40 border border-slate-800 rounded-xl p-4 flex flex-col justify-center">
                                <span className="text-xs text-slate-500 uppercase">Anomalies</span>
                                <span className={`text-2xl font-bold mt-1 ${nodes.filter(n => n.reconstruction_error > THRESHOLD).length > 0 ? 'text-red-500' : 'text-emerald-400'}`}>
                                    {nodes.filter(n => n.reconstruction_error > THRESHOLD).length}
                                </span>
                            </div>
                        </div>


                        {/* Model Performance Card */}
                        <div className="bg-slate-900/50 border border-slate-700 rounded-xl p-4 backdrop-blur-sm">
                            <h3 className="text-xs font-bold text-slate-400 uppercase tracking-widest mb-3">Model Performance</h3>
                            <div className="grid grid-cols-2 gap-4">
                                {/* Item 1 */}
                                <div className="flex flex-col">
                                    <span className="text-[10px] text-slate-500 uppercase font-semibold">Validation Accuracy</span>
                                    <span className="text-xl font-mono font-bold text-emerald-400">96.5%</span>
                                </div>
                                {/* Item 2 */}
                                <div className="flex flex-col">
                                    <span className="text-[10px] text-slate-500 uppercase font-semibold">F1-Score</span>
                                    <span className="text-xl font-mono font-bold text-cyan-400">94.2%</span>
                                </div>
                            </div>
                        </div>

                        {/* Graph Container */}
                        <div className="bg-slate-950/50 rounded-2xl border border-slate-800 p-4 flex-1 flex flex-col">
                            <h2 className="text-sm font-semibold mb-2 text-slate-400">Reconstruction Error (MSE)</h2>
                            {/* EXPLICIT HEIGHT FOR RECHARTS */}
                            <div className="flex-1 min-h-[200px] w-full relative">
                                <div className="absolute inset-0">
                                    <LiveGraph data={metrics} threshold={THRESHOLD} />
                                </div>
                            </div>
                        </div>
                    </div>

                </div>
            </main>
        </div>
    );
}
