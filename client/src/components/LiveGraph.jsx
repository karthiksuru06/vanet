import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';

export default function LiveGraph({ data, threshold }) {
    // Determine if we are above threshold for coloring
    const isAlert = data.length > 0 && data[data.length - 1].mse > threshold;

    return (
        <div className="w-full h-full p-2">
            {/* Explicit container with min dimensions to prevent Recharts collapse */}
            <div className="w-full h-full min-h-[150px] min-w-[200px]">
                <ResponsiveContainer width="100%" height="100%" debounce={50}>
                    <LineChart data={data}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                        <XAxis
                            dataKey="time"
                            stroke="#64748b"
                            fontSize={10}
                            tick={{ fill: '#64748b' }}
                            tickFormatter={(val) => val && val.split(':').length > 2 ? val.split(':')[2] : ''}
                        />
                        <YAxis stroke="#64748b" fontSize={10} domain={[0, 0.4]} tick={{ fill: '#64748b' }} />
                        <Tooltip
                            contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155', borderRadius: '8px' }}
                            itemStyle={{ color: '#06b6d4', fontFamily: 'monospace' }}
                        />
                        <ReferenceLine y={threshold} stroke="#ef4444" strokeDasharray="3 3" label="THRESHOLD" />
                        <Line
                            type="monotone"
                            dataKey="mse"
                            stroke={isAlert ? "#ef4444" : "#06b6d4"}
                            strokeWidth={2}
                            dot={false}
                            activeDot={{ r: 4, stroke: isAlert ? "#ef4444" : "#06b6d4", strokeWidth: 2 }}
                            isAnimationActive={false}
                        />
                    </LineChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}
