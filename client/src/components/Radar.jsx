import React from 'react';
import { motion } from 'framer-motion';

export default function Radar({ nodes }) {
    return (
        <div className="relative w-full h-full bg-slate-900/50 rounded-xl overflow-hidden border border-slate-700/50 shadow-inner">
            {/* Radar Grid */}
            <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.05)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.05)_1px,transparent_1px)] bg-[size:25%_25%]"></div>
            <div className="absolute inset-0 border-[0.5px] border-slate-700/30 rounded-full scale-[0.8]"></div>
            <div className="absolute inset-0 border-[0.5px] border-slate-700/30 rounded-full scale-[0.5]"></div>

            {/* Sweeping Line */}
            <motion.div
                animate={{ rotate: 360 }}
                transition={{ duration: 4, repeat: Infinity, ease: "linear" }}
                className="absolute w-full h-[1px] bg-gradient-to-r from-transparent via-cyan-500/50 to-transparent top-1/2 left-0 origin-center"
            />
            <motion.div
                animate={{ rotate: 360 }}
                transition={{ duration: 4, repeat: Infinity, ease: "linear" }}
                className="absolute top-1/2 left-1/2 w-[50%] h-[50%] bg-gradient-to-b from-cyan-500/10 to-transparent origin-top-left -translate-y-1/2"
                style={{ clipPath: 'polygon(0 0, 100% 0, 0 100%)' }}
            />

            {/* Nodes */}
            {nodes.map((node) => (
                <motion.div
                    key={node.id}
                    initial={false}
                    animate={{ left: `${node.x}%`, top: `${node.y}%` }}
                    transition={{ duration: 0.5, ease: "linear" }}
                    className="absolute w-3 h-3 -translate-x-1/2 -translate-y-1/2 flex items-center justify-center transform"
                >
                    <div className={`w-1.5 h-1.5 rounded-full ${node.type === 'anomaly' ? 'bg-red-500 shadow-[0_0_10px_#ef4444]' : 'bg-cyan-400 shadow-[0_0_8px_#06b6d4]'}`}></div>
                    {node.type === 'anomaly' && (
                        <motion.div
                            animate={{ scale: [1, 2], opacity: [0.8, 0] }}
                            transition={{ repeat: Infinity, duration: 1 }}
                            className="absolute w-full h-full rounded-full border border-red-500"
                        />
                    )}
                </motion.div>
            ))}

            <div className="absolute bottom-4 left-4 text-[10px] text-slate-400 font-mono">
                <div className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-cyan-400"></span> NORMAL NODE
                </div>
                <div className="flex items-center gap-2 mt-1">
                    <span className="w-2 h-2 rounded-full bg-red-500"></span> ANOMALY DETECTED
                </div>
            </div>
        </div>
    );
}
