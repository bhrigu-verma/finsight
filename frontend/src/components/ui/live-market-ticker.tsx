"use client";

import { cn } from "@/lib/utils";
import { motion } from "framer-motion";
import { TrendingUp, TrendingDown, Minus } from "lucide-react";
import { Marquee } from "./marquee";

interface TickerItem {
  symbol: string;
  price: number;
  change: number;
  changePercent: number;
}

interface LiveMarketTickerProps {
  className?: string;
  items?: TickerItem[];
}

const defaultItems: TickerItem[] = [
  { symbol: "NIFTY 50", price: 24850.45, change: 145.30, changePercent: 0.59 },
  { symbol: "SENSEX", price: 81342.10, change: 478.20, changePercent: 0.59 },
  { symbol: "BANK NIFTY", price: 53120.75, change: -210.40, changePercent: -0.39 },
  { symbol: "RELIANCE", price: 2945.60, change: 32.15, changePercent: 1.10 },
  { symbol: "TCS", price: 4120.30, change: -18.50, changePercent: -0.45 },
  { symbol: "INFY", price: 1890.25, change: 24.80, changePercent: 1.33 },
  { symbol: "HDFCBANK", price: 1720.90, change: 12.45, changePercent: 0.73 },
  { symbol: "ICICIBANK", price: 1280.55, change: -8.30, changePercent: -0.64 },
  { symbol: "BHARTIARTL", price: 1650.40, change: 45.20, changePercent: 2.82 },
  { symbol: "ITC", price: 465.30, change: 3.85, changePercent: 0.83 },
  { symbol: "SBIN", price: 825.15, change: -12.60, changePercent: -1.50 },
  { symbol: "WIPRO", price: 565.80, change: 8.90, changePercent: 1.60 },
  { symbol: "LT", price: 3450.25, change: -25.70, changePercent: -0.74 },
  { symbol: "TATAMOTORS", price: 985.60, change: 18.40, changePercent: 1.90 },
  { symbol: "ADANIENT", price: 3120.45, change: -45.80, changePercent: -1.45 },
];

export function LiveMarketTicker({ className, items = defaultItems }: LiveMarketTickerProps) {
  return (
    <div className={cn("border-y border-white/[0.06] bg-black/60 backdrop-blur-sm py-2", className)}>
      <Marquee speed={35} pauseOnHover>
        {items.map((item) => (
          <div
            key={item.symbol}
            className="flex items-center gap-2 px-4 text-sm"
          >
            <span className="font-medium text-white/70">{item.symbol}</span>
            <span className="font-mono text-white">₹{item.price.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</span>
            <span
              className={cn(
                "flex items-center gap-0.5 font-mono text-xs",
                item.change > 0
                  ? "text-emerald-400"
                  : item.change < 0
                  ? "text-red-400"
                  : "text-white/50"
              )}
            >
              {item.change > 0 ? (
                <TrendingUp className="h-3 w-3" />
              ) : item.change < 0 ? (
                <TrendingDown className="h-3 w-3" />
              ) : (
                <Minus className="h-3 w-3" />
              )}
              {item.change > 0 ? "+" : ""}
              {item.change.toFixed(2)} ({item.change > 0 ? "+" : ""}{item.changePercent.toFixed(2)}%)
            </span>
            <span className="mx-2 h-3 w-px bg-white/10" />
          </div>
        ))}
      </Marquee>
    </div>
  );
}
