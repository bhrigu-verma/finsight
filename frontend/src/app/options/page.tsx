"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Layers,
  TrendingUp,
  TrendingDown,
  Search,
  BarChart3,
  Activity,
  Target,
  ArrowUpDown,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import { GradientText } from "@/components/ui/gradient-text";

interface OptionData {
  strikePrice: number;
  callOI: number;
  callOIChange: number;
  callVolume: number;
  callLTP: number;
  callIV: number;
  callDelta: number;
  putOI: number;
  putOIChange: number;
  putVolume: number;
  putLTP: number;
  putIV: number;
  putDelta: number;
}

const spotPrice = 24850;

const mockOptions: OptionData[] = [
  { strikePrice: 24500, callOI: 1250000, callOIChange: 85000, callVolume: 420000, callLTP: 385.50, callIV: 14.2, callDelta: 0.72, putOI: 450000, putOIChange: -25000, putVolume: 180000, putLTP: 35.20, putIV: 15.8, putDelta: -0.28 },
  { strikePrice: 24600, callOI: 980000, callOIChange: 62000, callVolume: 380000, callLTP: 298.40, callIV: 13.8, callDelta: 0.65, putOI: 620000, putOIChange: 18000, putVolume: 220000, putLTP: 48.60, putIV: 14.5, putDelta: -0.35 },
  { strikePrice: 24700, callOI: 850000, callOIChange: 45000, callVolume: 350000, callLTP: 218.80, callIV: 13.2, callDelta: 0.58, putOI: 780000, putOIChange: 42000, putVolume: 280000, putLTP: 68.50, putIV: 13.9, putDelta: -0.42 },
  { strikePrice: 24800, callOI: 720000, callOIChange: 28000, callVolume: 410000, callLTP: 148.20, callIV: 12.6, callDelta: 0.52, putOI: 950000, putOIChange: 68000, putVolume: 380000, putLTP: 98.40, putIV: 13.2, putDelta: -0.48 },
  { strikePrice: 24850, callOI: 680000, callOIChange: 15000, callVolume: 520000, callLTP: 118.60, callIV: 12.2, callDelta: 0.50, putOI: 1020000, putOIChange: 82000, putVolume: 450000, putLTP: 118.50, putIV: 12.8, putDelta: -0.50 },
  { strikePrice: 24900, callOI: 1450000, callOIChange: 120000, callVolume: 480000, callLTP: 92.80, callIV: 12.8, callDelta: 0.45, putOI: 580000, putOIChange: 35000, putVolume: 220000, putLTP: 142.60, putIV: 13.5, putDelta: -0.55 },
  { strikePrice: 25000, callOI: 2200000, callOIChange: 185000, callVolume: 650000, callLTP: 58.40, callIV: 13.5, callDelta: 0.38, putOI: 420000, putOIChange: -12000, putVolume: 160000, putLTP: 208.20, putIV: 14.2, putDelta: -0.62 },
  { strikePrice: 25100, callOI: 1800000, callOIChange: 95000, callVolume: 380000, callLTP: 32.60, callIV: 14.1, callDelta: 0.28, putOI: 350000, putOIChange: -8000, putVolume: 120000, putLTP: 282.40, putIV: 15.0, putDelta: -0.72 },
  { strikePrice: 25200, callOI: 1650000, callOIChange: 72000, callVolume: 280000, callLTP: 18.80, callIV: 14.8, callDelta: 0.20, putOI: 280000, putOIChange: -15000, putVolume: 85000, putLTP: 368.60, putIV: 15.8, putDelta: -0.80 },
  { strikePrice: 25300, callOI: 1420000, callOIChange: 58000, callVolume: 190000, callLTP: 10.20, callIV: 15.5, callDelta: 0.12, putOI: 220000, putOIChange: -22000, putVolume: 55000, putLTP: 460.00, putIV: 16.5, putDelta: -0.88 },
];

function formatOI(val: number): string {
  if (val >= 1000000) return `${(val / 100000).toFixed(1)}L`;
  if (val >= 1000) return `${(val / 1000).toFixed(0)}K`;
  return val.toString();
}

const maxOI = Math.max(
  ...mockOptions.map((o) => Math.max(o.callOI, o.putOI))
);

const maxPainStrike = 24900;
const pcr = (
  mockOptions.reduce((s, o) => s + o.putOI, 0) /
  mockOptions.reduce((s, o) => s + o.callOI, 0)
).toFixed(2);

const expiryDates = ["13 Feb", "20 Feb", "27 Feb", "27 Mar", "24 Apr"];

export default function OptionsPage() {
  const [selectedSymbol, setSelectedSymbol] = useState("NIFTY");
  const [selectedExpiry, setSelectedExpiry] = useState(expiryDates[0]);

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-[1400px] px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-indigo-500/20 bg-indigo-500/5 px-3 py-1 text-xs font-medium text-indigo-400">
            <Layers className="h-3 w-3" />
            DERIVATIVES
          </div>
          <h1 className="text-3xl font-bold text-white">Options Chain</h1>
          <p className="mt-1 text-sm text-white/40">
            Real-time options chain with Greeks, OI analysis, and max pain
          </p>
        </div>

        {/* Controls */}
        <div className="mb-6 flex flex-wrap items-center gap-4">
          <div className="flex gap-2">
            {["NIFTY", "BANKNIFTY", "FINNIFTY"].map((sym) => (
              <button
                key={sym}
                onClick={() => setSelectedSymbol(sym)}
                className={`rounded-xl px-4 py-2 text-xs font-medium transition-all border ${
                  selectedSymbol === sym
                    ? "border-blue-500/20 bg-blue-500/10 text-blue-400"
                    : "border-white/[0.06] bg-white/[0.02] text-white/40 hover:text-white/60"
                }`}
              >
                {sym}
              </button>
            ))}
          </div>
          <div className="h-6 w-px bg-white/10" />
          <div className="flex gap-2">
            {expiryDates.map((exp) => (
              <button
                key={exp}
                onClick={() => setSelectedExpiry(exp)}
                className={`rounded-xl px-3 py-2 text-xs font-medium transition-all border ${
                  selectedExpiry === exp
                    ? "border-purple-500/20 bg-purple-500/10 text-purple-400"
                    : "border-white/[0.06] bg-white/[0.02] text-white/40 hover:text-white/60"
                }`}
              >
                {exp}
              </button>
            ))}
          </div>
          <div className="ml-auto text-sm">
            <span className="text-white/40">Spot: </span>
            <span className="font-mono font-bold text-white">
              {spotPrice.toLocaleString()}
            </span>
          </div>
        </div>

        {/* Key Metrics */}
        <div className="mb-6 grid grid-cols-2 gap-4 md:grid-cols-4">
          <div className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4">
            <div className="flex items-center gap-2 text-xs text-white/40">
              <Target className="h-3 w-3 text-amber-400" />
              Max Pain
            </div>
            <div className="mt-1 text-xl font-bold text-amber-400">{maxPainStrike.toLocaleString()}</div>
          </div>
          <div className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4">
            <div className="flex items-center gap-2 text-xs text-white/40">
              <ArrowUpDown className="h-3 w-3 text-blue-400" />
              PCR (OI)
            </div>
            <div className={`mt-1 text-xl font-bold ${parseFloat(pcr) > 1 ? "text-emerald-400" : "text-red-400"}`}>
              {pcr}
            </div>
          </div>
          <div className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4">
            <div className="flex items-center gap-2 text-xs text-white/40">
              <Activity className="h-3 w-3 text-purple-400" />
              IV Skew
            </div>
            <div className="mt-1 text-xl font-bold text-purple-400">-0.8%</div>
          </div>
          <div className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4">
            <div className="flex items-center gap-2 text-xs text-white/40">
              <BarChart3 className="h-3 w-3 text-cyan-400" />
              Total OI
            </div>
            <div className="mt-1 text-xl font-bold text-cyan-400">
              {formatOI(mockOptions.reduce((s, o) => s + o.callOI + o.putOI, 0))}
            </div>
          </div>
        </div>

        {/* Options Chain Table */}
        <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-x-auto">
          {/* Header */}
          <div className="grid grid-cols-[repeat(6,1fr)_80px_repeat(6,1fr)] gap-0 border-b border-white/[0.06] text-[10px] font-semibold uppercase tracking-wider">
            <div className="col-span-6 bg-emerald-500/5 p-3 text-center text-emerald-400">
              CALLS
            </div>
            <div className="bg-white/[0.03] p-3 text-center text-white/50">
              Strike
            </div>
            <div className="col-span-6 bg-red-500/5 p-3 text-center text-red-400">
              PUTS
            </div>
          </div>

          <div className="grid grid-cols-[repeat(6,1fr)_80px_repeat(6,1fr)] gap-0 border-b border-white/[0.06] text-[10px] font-medium text-white/30">
            {["OI", "OI Chg", "Volume", "LTP", "IV", "Delta"].map((h) => (
              <div key={`c-${h}`} className="bg-emerald-500/[0.02] px-2 py-2 text-center">{h}</div>
            ))}
            <div className="bg-white/[0.03] px-2 py-2 text-center text-white/50">Price</div>
            {["Delta", "IV", "LTP", "Volume", "OI Chg", "OI"].map((h) => (
              <div key={`p-${h}`} className="bg-red-500/[0.02] px-2 py-2 text-center">{h}</div>
            ))}
          </div>

          {/* Rows */}
          {mockOptions.map((opt) => {
            const isATM = opt.strikePrice === spotPrice;
            const isITMCall = opt.strikePrice < spotPrice;
            const isITMPut = opt.strikePrice > spotPrice;

            return (
              <div
                key={opt.strikePrice}
                className={`grid grid-cols-[repeat(6,1fr)_80px_repeat(6,1fr)] gap-0 border-b border-white/[0.03] text-xs transition-colors hover:bg-white/[0.02] ${
                  isATM ? "bg-white/[0.04]" : ""
                }`}
              >
                {/* Call Side */}
                <div className={`px-2 py-2.5 text-center font-mono ${isITMCall ? "bg-emerald-500/[0.04]" : ""}`}>
                  <div className="text-white/60">{formatOI(opt.callOI)}</div>
                  <div className="h-1 mt-1 rounded-full bg-white/[0.05]">
                    <div className="h-full rounded-full bg-emerald-500/40" style={{ width: `${(opt.callOI / maxOI) * 100}%` }} />
                  </div>
                </div>
                <div className={`px-2 py-2.5 text-center font-mono ${isITMCall ? "bg-emerald-500/[0.04]" : ""} ${opt.callOIChange > 0 ? "text-emerald-400" : "text-red-400"}`}>
                  {opt.callOIChange > 0 ? "+" : ""}{formatOI(opt.callOIChange)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono text-white/50 ${isITMCall ? "bg-emerald-500/[0.04]" : ""}`}>
                  {formatOI(opt.callVolume)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono font-medium text-white ${isITMCall ? "bg-emerald-500/[0.04]" : ""}`}>
                  {opt.callLTP.toFixed(2)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono text-white/40 ${isITMCall ? "bg-emerald-500/[0.04]" : ""}`}>
                  {opt.callIV}%
                </div>
                <div className={`px-2 py-2.5 text-center font-mono text-white/40 ${isITMCall ? "bg-emerald-500/[0.04]" : ""}`}>
                  {opt.callDelta.toFixed(2)}
                </div>

                {/* Strike Price */}
                <div className={`px-2 py-2.5 text-center font-mono font-bold ${
                  isATM ? "bg-blue-500/10 text-blue-400" : "bg-white/[0.03] text-white/70"
                }`}>
                  {opt.strikePrice.toLocaleString()}
                  {isATM && <div className="text-[8px] text-blue-400 mt-0.5">ATM</div>}
                </div>

                {/* Put Side */}
                <div className={`px-2 py-2.5 text-center font-mono text-white/40 ${isITMPut ? "bg-red-500/[0.04]" : ""}`}>
                  {Math.abs(opt.putDelta).toFixed(2)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono text-white/40 ${isITMPut ? "bg-red-500/[0.04]" : ""}`}>
                  {opt.putIV}%
                </div>
                <div className={`px-2 py-2.5 text-center font-mono font-medium text-white ${isITMPut ? "bg-red-500/[0.04]" : ""}`}>
                  {opt.putLTP.toFixed(2)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono text-white/50 ${isITMPut ? "bg-red-500/[0.04]" : ""}`}>
                  {formatOI(opt.putVolume)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono ${isITMPut ? "bg-red-500/[0.04]" : ""} ${opt.putOIChange > 0 ? "text-emerald-400" : "text-red-400"}`}>
                  {opt.putOIChange > 0 ? "+" : ""}{formatOI(opt.putOIChange)}
                </div>
                <div className={`px-2 py-2.5 text-center font-mono ${isITMPut ? "bg-red-500/[0.04]" : ""}`}>
                  <div className="text-white/60">{formatOI(opt.putOI)}</div>
                  <div className="h-1 mt-1 rounded-full bg-white/[0.05]">
                    <div className="h-full rounded-full bg-red-500/40" style={{ width: `${(opt.putOI / maxOI) * 100}%` }} />
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {/* Legend */}
        <div className="mt-4 flex items-center gap-6 text-xs text-white/30">
          <div className="flex items-center gap-2">
            <div className="h-3 w-6 rounded bg-emerald-500/[0.08]" />
            <span>ITM Call</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="h-3 w-6 rounded bg-red-500/[0.08]" />
            <span>ITM Put</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="h-3 w-6 rounded bg-blue-500/10" />
            <span>ATM Strike</span>
          </div>
        </div>
      </div>
    </div>
  );
}
