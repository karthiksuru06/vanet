import React from 'react';
import { ResponsiveContainer, ScatterChart, Scatter, XAxis, YAxis, Tooltip, Cell, ZAxis } from 'recharts';

// Threshold passed as prop from parent to ensure single source of truth
export default function TrafficMap({ nodes, threshold = 0.1114, isAttack }) {

    return (
        <div className="w-full h-full bg-slate-900/20 relative">
            <div className="absolute top-2 left-4 z-10 text-[10px] text-slate-500 font-mono tracking-widest pointer-events-none">
                GRID: 100x100
            </div>

            {/* Explicit wrapper size handled by parent usually, but here just use 100% */}
            <ResponsiveContainer width="100%" height="100%">
                <ScatterChart margin={{ top: 10, right: 10, bottom: 10, left: 10 }}>
                    <XAxis type="number" dataKey="x" name="x" domain={[0, 100]} hide />
                    <YAxis type="number" dataKey="y" name="y" domain={[0, 100]} hide />
                    {/* ZAxis for sizing bubbles if needed, or just let them be uniform */}
                    <ZAxis range={[50, 50]} />

                    <Tooltip
                        cursor={{ strokeDasharray: '3 3' }}
                        content={({ active, payload }) => {
                            if (active && payload && payload.length) {
                                const data = payload[0].payload;
                                return (
                                    <div className="bg-slate-900 border border-slate-700 p-2 rounded text-xs text-cyan-400 font-mono shadow-xl z-50">
                                        <p>ID: {data.id}</p>
                                        <p>POS: [{data.x}, {data.y}]</p>
                                        <p className={data.reconstruction_error > threshold ? "text-red-500" : "text-emerald-500"}>
                                            MSE: {data.reconstruction_error}
                                        </p>
                                    </div>
                                );
                            }
                            return null;
                        }}
                    />
                    <Scatter name="Vehicles" data={nodes} animationDuration={200}>
                        {nodes.map((entry, index) => {
                            const isAnomaly = entry.reconstruction_error > threshold;
                            return <Cell key={`cell-${index}`} fill={isAnomaly ? '#ef4444' : '#06b6d4'} />;
                        })}
                    </Scatter>
                </ScatterChart>
            </ResponsiveContainer>
        </div>
    );
}
