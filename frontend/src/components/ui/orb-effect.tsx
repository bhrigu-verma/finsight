"use client";

import { cn } from "@/lib/utils";
import { motion } from "framer-motion";

interface OrbEffectProps {
  className?: string;
}

export function OrbEffect({ className }: OrbEffectProps) {
  return (
    <div className={cn("pointer-events-none absolute inset-0 overflow-hidden", className)}>
      <motion.div
        animate={{
          x: [0, 100, -50, 80, 0],
          y: [0, -80, 60, -30, 0],
          scale: [1, 1.2, 0.9, 1.1, 1],
        }}
        transition={{ duration: 20, repeat: Infinity, ease: "easeInOut" }}
        className="absolute -left-32 -top-32 h-[500px] w-[500px] rounded-full bg-blue-600/20 blur-[120px]"
      />
      <motion.div
        animate={{
          x: [0, -60, 90, -40, 0],
          y: [0, 50, -70, 40, 0],
          scale: [1, 0.9, 1.15, 0.95, 1],
        }}
        transition={{ duration: 25, repeat: Infinity, ease: "easeInOut" }}
        className="absolute -right-32 top-1/3 h-[400px] w-[400px] rounded-full bg-purple-600/15 blur-[120px]"
      />
      <motion.div
        animate={{
          x: [0, 70, -30, 50, 0],
          y: [0, -40, 80, -60, 0],
          scale: [1, 1.1, 0.85, 1.05, 1],
        }}
        transition={{ duration: 22, repeat: Infinity, ease: "easeInOut" }}
        className="absolute -bottom-20 left-1/3 h-[350px] w-[350px] rounded-full bg-cyan-600/10 blur-[120px]"
      />
    </div>
  );
}
