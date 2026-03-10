"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  BarChart3,
  TrendingUp,
  TrendingDown,
  Filter,
  Layers,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import { GradientText } from "@/components/ui/gradient-text";

interface HeatmapStock {
  symbol: string;
  name: string;
  sector: string;
  marketCap: number;
  change: number;
  price: number;
  volume: string;
}

const sectors = [
  "All",
  "IT",
  "Banking",
  "Pharma",
  "Auto",
  "FMCG",
  "Energy",
  "Metals",
  "Realty",
  "Infra",
];

const mockData: HeatmapStock[] = [
  { symbol: "RELIANCE", name: "Reliance Industries", sector: "Energy", marketCap: 19.8, change: 1.2, price: 2945, volume: "12.4M" },
  { symbol: "TCS", name: "Tata Consultancy", sector: "IT", marketCap: 14.9, change: -0.4, price: 4120, volume: "3.2M" },
  { symbol: "HDFCBANK", name: "HDFC Bank", sector: "Banking", marketCap: 12.8, change: 0.8, price: 1720, volume: "8.7M" },
  { symbol: "INFY", name: "Infosys", sector: "IT", marketCap: 7.8, change: 1.5, price: 1890, volume: "5.1M" },
  { symbol: "ICICIBANK", name: "ICICI Bank", sector: "Banking", marketCap: 8.9, change: -0.6, price: 1280, volume: "6.3M" },
  { symbol: "HINDUNILVR", name: "Hindustan Unilever", sector: "FMCG", marketCap: 5.9, change: 0.3, price: 2510, volume: "2.1M" },
  { symbol: "ITC", name: "ITC Limited", sector: "FMCG", marketCap: 5.8, change: 0.8, price: 465, volume: "15.2M" },
  { symbol: "BHARTIARTL", name: "Bharti Airtel", sector: "IT", marketCap: 9.2, change: 2.8, price: 1650, volume: "4.8M" },
  { symbol: "SBIN", name: "State Bank of India", sector: "Banking", marketCap: 7.4, change: -1.5, price: 825, volume: "9.3M" },
  { symbol: "BAJFINANCE", name: "Bajaj Finance", sector: "Banking", marketCap: 4.5, change: 1.8, price: 7420, volume: "1.8M" },
  { symbol: "KOTAKBANK", name: "Kotak Mahindra Bank", sector: "Banking", marketCap: 3.8, change: 0.5, price: 1820, volume: "3.4M" },
  { symbol: "LT", name: "Larsen & Toubro", sector: "Infra", marketCap: 4.7, change: -0.7, price: 3450, volume: "2.5M" },
  { symbol: "SUNPHARMA", name: "Sun Pharma", sector: "Pharma", marketCap: 4.1, change: 2.1, price: 1720, volume: "3.8M" },
  { symbol: "TATAMOTORS", name: "Tata Motors", sector: "Auto", marketCap: 3.6, change: 1.9, price: 985, volume: "7.2M" },
  { symbol: "MARUTI", name: "Maruti Suzuki", sector: "Auto", marketCap: 3.8, change: -0.9, price: 11250, volume: "1.2M" },
  { symbol: "WIPRO", name: "Wipro", sector: "IT", marketCap: 2.9, change: 1.6, price: 565, volume: "6.4M" },
  { symbol: "ADANIENT", name: "Adani Enterprises", sector: "Energy", marketCap: 3.5, change: -1.5, price: 3120, volume: "4.1M" },
  { symbol: "TATASTEEL", name: "Tata Steel", sector: "Metals", marketCap: 2.1, change: -2.3, price: 145, volume: "18.5M" },
  { symbol: "NTPC", name: "NTPC", sector: "Energy", marketCap: 3.2, change: 0.6, price: 365, volume: "8.9M" },
  { symbol: "DRREDDY", name: "Dr Reddys Labs", sector: "Pharma", marketCap: 1.1, change: 1.8, price: 6420, volume: "0.9M" },
  { symbol: "HCLTECH", name: "HCL Technologies", sector: "IT", marketCap: 4.2, change: -0.2, price: 1780, volume: "2.8M" },
  { symbol: "TITAN", name: "Titan Company", sector: "FMCG", marketCap: 2.8, change: 1.1, price: 3560, volume: "1.5M" },
  { symbol: "AXISBANK", name: "Axis Bank", sector: "Banking", marketCap: 3.4, change: 0.4, price: 1180, volume: "5.6M" },
  { symbol: "M&M", name: "Mahindra & Mahindra", sector: "Auto", marketCap: 3.7, change: 2.4, price: 2850, volume: "3.1M" },
  { symbol: "DLF", name: "DLF", sector: "Realty", marketCap: 1.5, change: 3.2, price: 880, volume: "5.2M" },
  { symbol: "JSWSTEEL", name: "JSW Steel", sector: "Metals", marketCap: 1.8, change: -1.8, price: 920, volume: "4.5M" },
  { symbol: "HINDALCO", name: "Hindalco", sector: "Metals", marketCap: 1.4, change: -0.9, price: 625, volume: "6.1M" },
  { symbol: "CIPLA", name: "Cipla", sector: "Pharma", marketCap: 1.2, change: 0.9, price: 1480, volume: "2.2M" },
];

function getChangeColor(change: number): string {
  if (change >= 3) return "bg-emerald-500";
  if (change >= 2) return "bg-emerald-500/80";
  if (change >= 1) return "bg-emerald-500/60";
  if (change > 0) return "bg-emerald-500/40";
  if (change === 0) return "bg-white/10";
  if (change > -1) return "bg-red-500/40";
  if (change > -2) return "bg-red-500/60";
  if (change > -3) return "bg-red-500/80";
  return "bg-red-500";
}

function getTextColor(change: number): string {
  if (Math.abs(change) >= 2) return "text-white";
  if (Math.abs(change) >= 1) return "text-white/90";
  return "text-white/70";
}

export default function HeatmapPage() {
  const [selectedSector, setSelectedSector] = useState("All");
  const [viewMode, setViewMode] = useState<"treemap" | "grid">("treemap");

  const filteredData =
    selectedSector === "All"
      ? mockData
      : mockData.filter((s) => s.sector === selectedSector);

  const totalGainers = filteredData.filter((s) => s.change > 0).length;
  const totalLosers = filteredData.filter((s) => s.change < 0).length;
  const totalMarketCap = filteredData.reduce((s, d) => s + d.marketCap, 0);

  // Normalize sizes for treemap (min 60px, scale with market cap)
  const maxCap = Math.max(...filteredData.map((d) => d.marketCap));

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-7xl px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/5 px-3 py-1 text-xs font-medium text-emerald-400">
            <BarChart3 className="h-3 w-3" />
            MARKET OVERVIEW
          </div>
          <h1 className="text-3xl font-bold text-white">
            Market Heatmap
          </h1>
          <p className="mt-1 text-sm text-white/40">
            Visualize market performance at a glance
          </p>
        </div>

        {/* Stats Row */}
        <div className="mb-6 flex items-center gap-6">
          <div className="flex items-center gap-2 text-sm">
            <TrendingUp className="h-4 w-4 text-emerald-400" />
            <span className="text-emerald-400 font-medium">{totalGainers}</span>
            <span className="text-white/40">Gainers</span>
          </div>
          <div className="flex items-center gap-2 text-sm">
            <TrendingDown className="h-4 w-4 text-red-400" />
            <span className="text-red-400 font-medium">{totalLosers}</span>
            <span className="text-white/40">Losers</span>
          </div>
          <div className="h-4 w-px bg-white/10" />
          <div className="text-sm text-white/40">
            Market Cap: <span className="text-white font-medium">₹{totalMarketCap.toFixed(1)}L Cr</span>
          </div>
        </div>

        {/* Sector Filters */}
        <div className="mb-6 flex flex-wrap gap-2">
          {sectors.map((sector) => (
            <button
              key={sector}
              onClick={() => setSelectedSector(sector)}
              className={`rounded-xl px-4 py-2 text-xs font-medium transition-all ${
                selectedSector === sector
                  ? "bg-blue-500/10 text-blue-400 border border-blue-500/20"
                  : "text-white/40 hover:text-white/60 border border-white/[0.06] bg-white/[0.02]"
              }`}
            >
              {sector}
            </button>
          ))}
        </div>

        {/* Color Legend */}
        <div className="mb-6 flex items-center gap-2 text-xs text-white/40">
          <span>-3%+</span>
          <div className="flex gap-0.5">
            <div className="h-3 w-6 rounded-sm bg-red-500" />
            <div className="h-3 w-6 rounded-sm bg-red-500/80" />
            <div className="h-3 w-6 rounded-sm bg-red-500/60" />
            <div className="h-3 w-6 rounded-sm bg-red-500/40" />
            <div className="h-3 w-6 rounded-sm bg-white/10" />
            <div className="h-3 w-6 rounded-sm bg-emerald-500/40" />
            <div className="h-3 w-6 rounded-sm bg-emerald-500/60" />
            <div className="h-3 w-6 rounded-sm bg-emerald-500/80" />
            <div className="h-3 w-6 rounded-sm bg-emerald-500" />
          </div>
          <span>+3%+</span>
        </div>

        {/* Heatmap Grid */}
        <div className="flex flex-wrap gap-1">
          {filteredData
            .sort((a, b) => b.marketCap - a.marketCap)
            .map((stock, i) => {
              const sizeRatio = stock.marketCap / maxCap;
              const minW = 80;
              const maxW = 220;
              const w = minW + sizeRatio * (maxW - minW);
              const h = Math.max(70, w * 0.65);

              return (
                <motion.div
                  key={stock.symbol}
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: i * 0.02, duration: 0.3 }}
                  whileHover={{ scale: 1.05, zIndex: 10 }}
                  className={`relative flex cursor-pointer flex-col items-center justify-center rounded-lg ${getChangeColor(stock.change)} p-2 transition-all`}
                  style={{ width: `${w}px`, height: `${h}px`, flexGrow: sizeRatio }}
                  title={`${stock.name}\n₹${stock.price.toLocaleString()} (${stock.change > 0 ? "+" : ""}${stock.change}%)\nVolume: ${stock.volume}`}
                >
                  <span className={`font-bold text-xs ${getTextColor(stock.change)}`}>
                    {stock.symbol}
                  </span>
                  <span className={`text-[10px] font-mono ${getTextColor(stock.change)}`}>
                    {stock.change > 0 ? "+" : ""}{stock.change.toFixed(1)}%
                  </span>
                  {w > 100 && (
                    <span className="text-[9px] text-white/40 mt-0.5">
                      ₹{stock.price.toLocaleString()}
                    </span>
                  )}
                </motion.div>
              );
            })}
        </div>

        {/* Sector Summary */}
        <div className="mt-8 grid grid-cols-2 gap-4 md:grid-cols-5">
          {["IT", "Banking", "Pharma", "Auto", "Energy"].map((sector) => {
            const sectorStocks = mockData.filter((s) => s.sector === sector);
            const avgChange =
              sectorStocks.reduce((sum, s) => sum + s.change, 0) / sectorStocks.length;
            return (
              <div
                key={sector}
                className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4"
              >
                <div className="text-xs text-white/40">{sector}</div>
                <div
                  className={`mt-1 text-lg font-bold ${
                    avgChange >= 0 ? "text-emerald-400" : "text-red-400"
                  }`}
                >
                  {avgChange >= 0 ? "+" : ""}{avgChange.toFixed(2)}%
                </div>
                <div className="mt-1 text-[10px] text-white/30">
                  {sectorStocks.length} stocks
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
