import React, { useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import LoginPhase from './components/LoginPhase';
import BootPhase from './components/BootPhase';
import DashboardPhase from './components/DashboardPhase';

function App() {
  const [phase, setPhase] = useState(1);

  return (
    <div className="w-full h-screen bg-cyber-dark text-white overflow-hidden">
      <AnimatePresence mode="wait">
        {phase === 1 && (
          <motion.div
            key="login"
            exit={{ opacity: 0, scale: 1.1, filter: "blur(10px)" }}
            transition={{ duration: 0.8 }}
            className="w-full h-full"
          >
            <LoginPhase onComplete={() => setPhase(2)} />
          </motion.div>
        )}

        {phase === 2 && (
          <motion.div
            key="boot"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0, y: -100 }} // Curtain reveal effect can be simulated here
            transition={{ duration: 0.5 }}
            className="w-full h-full"
          >
            <BootPhase onComplete={() => setPhase(3)} />
          </motion.div>
        )}

        {phase === 3 && (
          <motion.div
            key="dashboard"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.8, ease: "easeOut" }}
            className="w-full h-full"
          >
            <DashboardPhase />
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

export default App;
