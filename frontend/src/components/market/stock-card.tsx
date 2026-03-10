"use client";

import Link from "next/link";
import { cn, formatPercent, gainLossColor, formatCurrency } from "@/lib/utils";
import { SpotlightCard } from "@/components/ui/spotlight";
import { TrendingUp, TrendingDown } from "lucide-react";

interface StockCardProps {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
  className?: string;
}

export function StockCard({
  symbol,
  name,
  price,
  change,
  changePercent,
  className,
}: StockCardProps) {
  const isPositive = change >= 0;

  return (
    <Link href={`/company/${symbol}`}>
      <SpotlightCard
        className={cn(
          "cursor-pointer transition-all duration-200 hover:border-blue-500/30",
          className
        )}
      >
        <div className="flex items-start justify-between">
          <div>
            <p className="font-mono text-sm font-semibold">{symbol}</p>
            <p className="mt-0.5 text-xs text-muted-foreground truncate max-w-[120px]">
              {name}
            </p>
          </div>
          {isPositive ? (
            <TrendingUp className="h-4 w-4 text-gain" />
          ) : (
            <TrendingDown className="h-4 w-4 text-loss" />
          )}
        </div>
        <div className="mt-3">
          <p className="text-lg font-semibold">{formatCurrency(price)}</p>
          <p className={cn("text-sm font-medium", gainLossColor(change))}>
            {change >= 0 ? "+" : ""}
            {change.toFixed(2)} ({formatPercent(changePercent)})
          </p>
        </div>
      </SpotlightCard>
    </Link>
  );
}
