"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Plus,
  Star,
  TrendingUp,
  TrendingDown,
  MoreVertical,
  Search,
  Bell,
  GripVertical,
  Trash2,
  Edit2,
  Eye,
  ArrowUpRight,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import Link from "next/link";

interface WatchlistStock {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
  volume: string;
  dayHigh: number;
  dayLow: number;
  sparkline: number[];
}

const mockWatchlists = [
  { id: "1", name: "My Picks", count: 8, isDefault: true },
  { id: "2", name: "Dividend Stocks", count: 5, isDefault: false },
  { id: "3", name: "Small Cap Gems", count: 12, isDefault: false },
  { id: "4", name: "Sector: IT", count: 6, isDefault: false },
];

const mockStocks: WatchlistStock[] = [
  { symbol: "RELIANCE", name: "Reliance Industries", price: 2945.60, change: 32.15, changePercent: 1.10, volume: "12.4M", dayHigh: 2968.00, dayLow: 2910.50, sparkline: [2900, 2920, 2910, 2940, 2935, 2950, 2945] },
  { symbol: "TCS", name: "Tata Consultancy Services", price: 4120.30, change: -18.50, changePercent: -0.45, volume: "3.2M", dayHigh: 4150.00, dayLow: 4100.00, sparkline: [4140, 4150, 4130, 4110, 4115, 4125, 4120] },
  { symbol: "HDFCBANK", name: "HDFC Bank", price: 1720.90, change: 12.45, changePercent: 0.73, volume: "8.7M", dayHigh: 1730.00, dayLow: 1705.00, sparkline: [1705, 1710, 1715, 1710, 1720, 1718, 1720] },
  { symbol: "INFY", name: "Infosys", price: 1890.25, change: 24.80, changePercent: 1.33, volume: "5.1M", dayHigh: 1895.00, dayLow: 1860.00, sparkline: [1860, 1870, 1875, 1880, 1885, 1890, 1890] },
  { symbol: "BHARTIARTL", name: "Bharti Airtel", price: 1650.40, change: 45.20, changePercent: 2.82, volume: "4.8M", dayHigh: 1660.00, dayLow: 1600.00, sparkline: [1600, 1610, 1625, 1640, 1650, 1645, 1650] },
  { symbol: "ITC", name: "ITC Limited", price: 465.30, change: 3.85, changePercent: 0.83, volume: "15.2M", dayHigh: 468.00, dayLow: 460.00, sparkline: [460, 462, 463, 465, 464, 466, 465] },
  { symbol: "SBIN", name: "State Bank of India", price: 825.15, change: -12.60, changePercent: -1.50, volume: "9.3M", dayHigh: 840.00, dayLow: 820.00, sparkline: [840, 835, 830, 825, 828, 822, 825] },
  { symbol: "WIPRO", name: "Wipro Limited", price: 565.80, change: 8.90, changePercent: 1.60, volume: "6.4M", dayHigh: 570.00, dayLow: 555.00, sparkline: [555, 558, 560, 562, 564, 566, 565] },
];

function MiniSparkline({ data, positive }: { data: number[]; positive: boolean }) {
  const min = Math.min(...data);
  const max = Math.max(...data);
  const range = max - min || 1;
  const width = 80;
  const height = 28;

  const points = data
    .map((v, i) => {
      const x = (i / (data.length - 1)) * width;
      const y = height - ((v - min) / range) * height;
      return `${x},${y}`;
    })
    .join(" ");

  return (
    <svg width={width} height={height} className="overflow-visible">
      <polyline
        points={points}
        fill="none"
        stroke={positive ? "#22c55e" : "#ef4444"}
        strokeWidth="1.5"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}

export default function WatchlistPage() {
  const [activeList, setActiveList] = useState("1");
  const [searchQuery, setSearchQuery] = useState("");
  const [showAddStock, setShowAddStock] = useState(false);

  const filteredStocks = mockStocks.filter(
    (s) =>
      s.symbol.toLowerCase().includes(searchQuery.toLowerCase()) ||
      s.name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-7xl px-4 py-8">
        {/* Header */}
        <div className="mb-8 flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-white">Watchlists</h1>
            <p className="mt-1 text-sm text-white/40">
              Track your favorite stocks in real-time
            </p>
          </div>
          <button
            onClick={() => setShowAddStock(true)}
            className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-blue-500 to-violet-500 px-5 py-2.5 text-sm font-semibold text-white shadow-lg shadow-blue-500/20 transition-all hover:shadow-blue-500/30"
          >
            <Plus className="h-4 w-4" />
            New Watchlist
          </button>
        </div>

        <div className="grid gap-6 lg:grid-cols-[280px_1fr]">
          {/* Sidebar - Watchlist List */}
          <div className="space-y-2">
            {mockWatchlists.map((list) => (
              <motion.button
                key={list.id}
                whileHover={{ x: 4 }}
                onClick={() => setActiveList(list.id)}
                className={`flex w-full items-center gap-3 rounded-xl px-4 py-3 text-left transition-all ${
                  activeList === list.id
                    ? "border border-blue-500/20 bg-blue-500/[0.08] text-white"
                    : "border border-transparent text-white/50 hover:bg-white/[0.03] hover:text-white/70"
                }`}
              >
                <Star
                  className={`h-4 w-4 ${
                    activeList === list.id ? "fill-blue-400 text-blue-400" : ""
                  }`}
                />
                <div className="flex-1">
                  <div className="text-sm font-medium">{list.name}</div>
                  <div className="text-xs text-white/30">{list.count} stocks</div>
                </div>
                {list.isDefault && (
                  <span className="rounded-full bg-white/[0.06] px-2 py-0.5 text-[10px] text-white/30">
                    Default
                  </span>
                )}
              </motion.button>
            ))}

            <button className="flex w-full items-center gap-3 rounded-xl border border-dashed border-white/[0.08] px-4 py-3 text-sm text-white/30 transition-all hover:border-white/[0.15] hover:text-white/50">
              <Plus className="h-4 w-4" />
              Create new list
            </button>
          </div>

          {/* Main Content */}
          <div>
            {/* Search & Actions Bar */}
            <div className="mb-4 flex items-center gap-3">
              <div className="relative flex-1">
                <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/30" />
                <input
                  type="text"
                  placeholder="Search in watchlist..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] py-2.5 pl-10 pr-4 text-sm text-white placeholder:text-white/30 outline-none focus:border-blue-500/30"
                />
              </div>
              <button className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-2.5 text-white/40 hover:text-white/60">
                <Bell className="h-4 w-4" />
              </button>
              <button
                onClick={() => setShowAddStock(true)}
                className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-2.5 text-white/40 hover:text-white/60"
              >
                <Plus className="h-4 w-4" />
              </button>
            </div>

            {/* Stocks Table */}
            <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
              {/* Table Header */}
              <div className="grid grid-cols-[1fr_100px_120px_100px_80px_100px_40px] gap-4 border-b border-white/[0.06] px-4 py-3 text-xs font-medium text-white/30">
                <div>Stock</div>
                <div className="text-right">Price</div>
                <div className="text-right">Change</div>
                <div className="text-right">Volume</div>
                <div className="text-center">Chart</div>
                <div className="text-right">Day Range</div>
                <div />
              </div>

              {/* Stock Rows */}
              {filteredStocks.map((stock, i) => (
                <motion.div
                  key={stock.symbol}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: i * 0.05 }}
                  className="group grid grid-cols-[1fr_100px_120px_100px_80px_100px_40px] items-center gap-4 border-b border-white/[0.03] px-4 py-3 transition-colors hover:bg-white/[0.02]"
                >
                  {/* Stock Info */}
                  <Link href={`/company/${stock.symbol}`} className="flex items-center gap-3">
                    <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500/20 to-purple-500/20 text-xs font-bold text-blue-400">
                      {stock.symbol.slice(0, 2)}
                    </div>
                    <div>
                      <div className="text-sm font-medium text-white group-hover:text-blue-400 transition-colors">
                        {stock.symbol}
                      </div>
                      <div className="text-xs text-white/30 truncate max-w-[180px]">
                        {stock.name}
                      </div>
                    </div>
                  </Link>

                  {/* Price */}
                  <div className="text-right font-mono text-sm text-white">
                    ₹{stock.price.toLocaleString("en-IN", { minimumFractionDigits: 2 })}
                  </div>

                  {/* Change */}
                  <div className="text-right">
                    <span
                      className={`inline-flex items-center gap-1 rounded-lg px-2 py-1 text-xs font-medium ${
                        stock.change >= 0
                          ? "bg-emerald-500/10 text-emerald-400"
                          : "bg-red-500/10 text-red-400"
                      }`}
                    >
                      {stock.change >= 0 ? (
                        <TrendingUp className="h-3 w-3" />
                      ) : (
                        <TrendingDown className="h-3 w-3" />
                      )}
                      {stock.change >= 0 ? "+" : ""}
                      {stock.changePercent.toFixed(2)}%
                    </span>
                  </div>

                  {/* Volume */}
                  <div className="text-right font-mono text-xs text-white/40">
                    {stock.volume}
                  </div>

                  {/* Sparkline */}
                  <div className="flex justify-center">
                    <MiniSparkline
                      data={stock.sparkline}
                      positive={stock.change >= 0}
                    />
                  </div>

                  {/* Day Range */}
                  <div className="text-right">
                    <div className="text-[10px] text-white/30">
                      {stock.dayLow.toFixed(0)} - {stock.dayHigh.toFixed(0)}
                    </div>
                    <div className="mt-1 h-1 rounded-full bg-white/[0.06]">
                      <div
                        className="h-full rounded-full bg-blue-400/50"
                        style={{
                          width: `${
                            ((stock.price - stock.dayLow) /
                              (stock.dayHigh - stock.dayLow)) *
                            100
                          }%`,
                        }}
                      />
                    </div>
                  </div>

                  {/* Actions */}
                  <div className="flex justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                    <button className="rounded-lg p-1 text-white/30 hover:bg-white/[0.06] hover:text-white/60">
                      <MoreVertical className="h-4 w-4" />
                    </button>
                  </div>
                </motion.div>
              ))}

              {filteredStocks.length === 0 && (
                <div className="py-12 text-center text-sm text-white/30">
                  No stocks found. Try a different search.
                </div>
              )}
            </div>

            {/* Quick Stats */}
            <div className="mt-6 grid grid-cols-3 gap-4">
              {[
                { label: "Total Gainers", value: "5", color: "text-emerald-400" },
                { label: "Total Losers", value: "2", color: "text-red-400" },
                { label: "Unchanged", value: "1", color: "text-white/40" },
              ].map((stat) => (
                <div
                  key={stat.label}
                  className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4 text-center"
                >
                  <div className={`text-2xl font-bold ${stat.color}`}>{stat.value}</div>
                  <div className="mt-1 text-xs text-white/30">{stat.label}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
