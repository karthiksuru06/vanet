import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const bootLines = [
    ">> Initializing Secure Kernel...",
    ">> Verifying Handshake Protocols...",
    ">> Connecting to VANET Satellite Uplink...",
    ">> Loading LSTM Anomaly Detection Weights...",
    ">> Analyzing Network Topography...",
    ">> Encrypting Data Link Layer...",
    ">> SYSTEM READY."
];

export default function BootPhase({ onComplete }) {
    const [lines, setLines] = useState([]);
    const [progress, setProgress] = useState(0);

    useEffect(() => {
        // Reveal lines one by one
        let lineDelay = 0;
        bootLines.forEach((line, index) => {
            setTimeout(() => {
                setLines(prev => [...prev, line]);
            }, lineDelay);
            lineDelay += Math.random() * 800 + 400; // Random delay between 400ms and 1200ms
        });

        // Progress bar
        const interval = setInterval(() => {
            setProgress(prev => {
                if (prev >= 100) {
                    clearInterval(interval);
                    setTimeout(onComplete, 800); // Wait a bit after 100%
                    return 100;
                }
                return prev + Math.random() * 2; // Random increment
            });
        }, 50);

        return () => clearInterval(interval);
    }, [onComplete]);

    return (
        <div className="w-full h-screen bg-black flex flex-col items-center justify-center font-mono p-8 text-green-500 overflow-hidden relative">
            <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,_#111_0%,_#000_100%)]"></div>

            {/* CRT Scanline effect */}
            <div className="absolute inset-0 bg-[linear-gradient(rgba(18,16,16,0)_50%,rgba(0,0,0,0.25)_50%),linear-gradient(90deg,rgba(255,0,0,0.06),rgba(0,255,0,0.02),rgba(0,0,255,0.06))] bg-[size:100%_2px,3px_100%] pointer-events-none z-20"></div>

            <div className="z-10 w-full max-w-2xl">
                <div className="h-64 overflow-y-auto mb-8 flex flex-col-reverse">
                    <div className="flex flex-col gap-2">
                        {lines.map((line, i) => (
                            <motion.div
                                key={i}
                                initial={{ opacity: 0, x: -10 }}
                                animate={{ opacity: 1, x: 0 }}
                                className="text-sm md:text-base text-cyber-cyan/80"
                            >
                                <span className="mr-2 text-cyber-cyan">{line.startsWith(">>") ? ">>" : ""}</span>
                                {line.replace(">>", "")}
                            </motion.div>
                        ))}
                    </div>
                </div>

                {/* Progress Bar */}
                <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden relative border border-slate-700">
                    <motion.div
                        className="h-full bg-cyber-cyan shadow-[0_0_10px_#06b6d4]"
                        style={{ width: `${progress}%` }}
                    />
                </div>
                <div className="mt-2 flex justify-between text-xs text-slate-500">
                    <span>{Math.floor(progress)}% COMPLETE</span>
                    <span className="animate-pulse">{progress === 100 ? "LAUNCHING..." : "LOADINGMODULES"}</span>
                </div>
            </div>
        </div>
    );
}
