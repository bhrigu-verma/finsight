"use client";

import { cn } from "@/lib/utils";

export function ShimmerButton({
  children,
  className,
  ...props
}: React.ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button
      className={cn(
        "group relative inline-flex items-center justify-center overflow-hidden rounded-lg",
        "bg-gradient-to-br from-blue-600 to-blue-700 px-6 py-3 font-medium text-white",
        "transition-all duration-300 hover:shadow-lg hover:shadow-blue-500/25",
        "active:scale-[0.98]",
        className
      )}
      {...props}
    >
      <span className="absolute inset-0 overflow-hidden rounded-lg">
        <span className="absolute inset-0 animate-shimmer bg-gradient-to-r from-transparent via-white/10 to-transparent" />
      </span>
      <span className="relative">{children}</span>
    </button>
  );
}
