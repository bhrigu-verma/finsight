"use client";

import { cn } from "@/lib/utils";

interface AnimatedGridProps {
  className?: string;
  columns?: number;
  rows?: number;
}

export function AnimatedGrid({
  className,
  columns = 12,
  rows = 8,
}: AnimatedGridProps) {
  return (
    <div
      className={cn(
        "pointer-events-none absolute inset-0 overflow-hidden opacity-[0.03]",
        className
      )}
    >
      <div
        className="h-full w-full"
        style={{
          backgroundImage: `
            linear-gradient(rgba(255,255,255,0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255,255,255,0.1) 1px, transparent 1px)
          `,
          backgroundSize: `${100 / columns}% ${100 / rows}%`,
        }}
      />
      {/* Animated scanning line */}
      <div className="absolute inset-0">
        <div className="animate-scan absolute left-0 right-0 h-px bg-gradient-to-r from-transparent via-blue-500/40 to-transparent" />
      </div>
    </div>
  );
}
