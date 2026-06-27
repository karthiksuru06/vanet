import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Shield, Lock, User } from 'lucide-react';

export default function LoginPhase({ onComplete }) {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');

    const handleLogin = (e) => {
        e.preventDefault();
        onComplete();
    };

    return (
        <div className="relative w-full h-screen flex items-center justify-center overflow-hidden bg-cyber-dark">
            {/* Background Animation */}
            <div className="absolute inset-0 z-0">
                <div className="absolute inset-0 bg-[linear-gradient(rgba(6,182,212,0.05)_1px,transparent_1px),linear-gradient(90deg,rgba(6,182,212,0.05)_1px,transparent_1px)] bg-[size:40px_40px] [mask-image:radial-gradient(ellipse_60%_60%_at_50%_50%,#000_70%,transparent_100%)]"></div>
                <motion.div
                    animate={{ opacity: [0.3, 0.6, 0.3] }}
                    transition={{ duration: 4, repeat: Infinity }}
                    className="absolute inset-0 bg-[radial-gradient(circle_800px_at_50%_50%,rgba(6,182,212,0.1),transparent)]"
                />
            </div>

            <motion.div
                initial={{ opacity: 0, scale: 0.9, y: 20 }}
                animate={{ opacity: 1, scale: 1, y: 0 }}
                transition={{ duration: 0.8 }}
                className="z-10 w-full max-w-md p-8 rounded-2xl glass-panel border border-white/10"
            >
                <div className="flex flex-col items-center mb-8">
                    <div className="w-16 h-16 rounded-full bg-cyber-cyan/10 flex items-center justify-center mb-4 border border-cyber-cyan/50 shadow-[0_0_15px_rgba(6,182,212,0.5)]">
                        <Shield className="w-8 h-8 text-cyber-cyan" />
                    </div>
                    <h1 className="text-2xl font-bold tracking-wider text-white">VANET GUARD</h1>
                    <p className="text-slate-400 text-sm tracking-widest mt-1">SECURE ACCESS TERMINAL</p>
                </div>

                <form onSubmit={handleLogin} className="space-y-6">
                    <div className="relative group">
                        <User className="absolute left-3 top-3 w-5 h-5 text-slate-500 group-focus-within:text-cyber-cyan transition-colors" />
                        <input
                            type="text"
                            placeholder="AGENT ID"
                            className="w-full bg-slate-800/50 border border-slate-700 rounded-lg py-2.5 pl-10 pr-4 text-white placeholder-slate-500 focus:outline-none focus:border-cyber-cyan focus:ring-1 focus:ring-cyber-cyan transition-all font-mono"
                            value={username}
                            onChange={(e) => setUsername(e.target.value)}
                        />
                    </div>
                    <div className="relative group">
                        <Lock className="absolute left-3 top-3 w-5 h-5 text-slate-500 group-focus-within:text-cyber-cyan transition-colors" />
                        <input
                            type="password"
                            placeholder="ACCESS CODE"
                            className="w-full bg-slate-800/50 border border-slate-700 rounded-lg py-2.5 pl-10 pr-4 text-white placeholder-slate-500 focus:outline-none focus:border-cyber-cyan focus:ring-1 focus:ring-cyber-cyan transition-all font-mono"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                        />
                    </div>

                    <motion.button
                        whileHover={{ scale: 1.02, boxShadow: "0 0 20px rgba(6, 182, 212, 0.4)" }}
                        whileTap={{ scale: 0.98 }}
                        className="w-full bg-cyan-600/20 border border-cyber-cyan text-cyber-cyan font-bold py-3 rounded-lg hover:bg-cyber-cyan hover:text-black transition-all uppercase tracking-widest relative overflow-hidden group"
                    >
                        <span className="relative z-10">Initialize System</span>
                        <div className="absolute inset-0 bg-cyber-cyan/10 translate-y-full group-hover:translate-y-0 transition-transform duration-300"></div>
                    </motion.button>
                </form>

                <div className="mt-6 flex justify-between text-xs text-slate-500 font-mono">
                    <span>V.2.4.0</span>
                    <span className="animate-pulse text-cyber-cyan">SYSTEM ONLINE</span>
                </div>
            </motion.div>
        </div>
    );
}
