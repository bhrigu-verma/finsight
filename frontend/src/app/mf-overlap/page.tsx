"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Layers,
  Search,
  Plus,
  X,
  BarChart3,
  PieChart,
  AlertTriangle,
  ArrowRight,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import { GradientText } from "@/components/ui/gradient-text";

interface MutualFund {
  id: string;
  name: string;
  amc: string;
  category: string;
  aum: string;
  nav: number;
  returns1y: number;
}

interface Holding {
  stock: string;
  symbol: string;
  fund1Weight: number;
  fund2Weight: number;
}

const mockFunds: MutualFund[] = [
  { id: "1", name: "Axis Bluechip Fund", amc: "Axis", category: "Large Cap", aum: "₹34,250 Cr", nav: 52.48, returns1y: 18.2 },
  { id: "2", name: "Mirae Asset Large Cap", amc: "Mirae Asset", category: "Large Cap", aum: "₹38,120 Cr", nav: 98.62, returns1y: 22.5 },
  { id: "3", name: "SBI Bluechip Fund", amc: "SBI", category: "Large Cap", aum: "₹42,180 Cr", nav: 78.35, returns1y: 19.8 },
  { id: "4", name: "ICICI Pru Bluechip", amc: "ICICI", category: "Large Cap", aum: "₹51,200 Cr", nav: 86.12, returns1y: 21.3 },
  { id: "5", name: "Parag Parikh Flexi Cap", amc: "PPFAS", category: "Flexi Cap", aum: "₹56,800 Cr", nav: 72.45, returns1y: 28.6 },
  { id: "6", name: "Kotak Flexi Cap Fund", amc: "Kotak", category: "Flexi Cap", aum: "₹45,300 Cr", nav: 68.90, returns1y: 24.1 },
  { id: "7", name: "HDFC Mid-Cap Opp", amc: "HDFC", category: "Mid Cap", aum: "₹52,400 Cr", nav: 145.20, returns1y: 32.4 },
  { id: "8", name: "Nippon India Small Cap", amc: "Nippon", category: "Small Cap", aum: "₹48,100 Cr", nav: 165.80, returns1y: 38.5 },
];

const mockOverlap: Holding[] = [
  { stock: "HDFC Bank", symbol: "HDFCBANK", fund1Weight: 8.2, fund2Weight: 7.5 },
  { stock: "ICICI Bank", symbol: "ICICIBANK", fund1Weight: 6.8, fund2Weight: 7.2 },
  { stock: "Infosys", symbol: "INFY", fund1Weight: 5.5, fund2Weight: 6.1 },
  { stock: "Reliance", symbol: "RELIANCE", fund1Weight: 7.2, fund2Weight: 8.4 },
  { stock: "TCS", symbol: "TCS", fund1Weight: 4.8, fund2Weight: 5.2 },
  { stock: "Bharti Airtel", symbol: "BHARTIARTL", fund1Weight: 4.2, fund2Weight: 3.8 },
  { stock: "ITC", symbol: "ITC", fund1Weight: 3.5, fund2Weight: 4.1 },
  { stock: "Kotak Bank", symbol: "KOTAKBANK", fund1Weight: 3.2, fund2Weight: 2.8 },
  { stock: "L&T", symbol: "LT", fund1Weight: 2.8, fund2Weight: 3.5 },
  { stock: "Axis Bank", symbol: "AXISBANK", fund1Weight: 2.5, fund2Weight: 2.2 },
];

export default function MFOverlapPage() {
  const [fund1, setFund1] = useState<MutualFund | null>(null);
  const [fund2, setFund2] = useState<MutualFund | null>(null);
  const [search1, setSearch1] = useState("");
  const [search2, setSearch2] = useState("");
  const [showResults, setShowResults] = useState(false);
  const [showDropdown1, setShowDropdown1] = useState(false);
  const [showDropdown2, setShowDropdown2] = useState(false);

  const filteredFunds1 = mockFunds.filter(
    (f) =>
      f.id !== fund2?.id &&
      (f.name.toLowerCase().includes(search1.toLowerCase()) ||
        f.amc.toLowerCase().includes(search1.toLowerCase()))
  );

  const filteredFunds2 = mockFunds.filter(
    (f) =>
      f.id !== fund1?.id &&
      (f.name.toLowerCase().includes(search2.toLowerCase()) ||
        f.amc.toLowerCase().includes(search2.toLowerCase()))
  );

  const handleCompare = () => {
    if (fund1 && fund2) {
      setShowResults(true);
    }
  };

  const overlapPercentage = 68.5;
  const uniqueToFund1 = 12;
  const uniqueToFund2 = 15;
  const commonStocks = mockOverlap.length;
  const totalOverlapWeight = mockOverlap.reduce(
    (s, h) => s + Math.min(h.fund1Weight, h.fund2Weight),
    0
  );

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-6xl px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-indigo-500/20 bg-indigo-500/5 px-3 py-1 text-xs font-medium text-indigo-400">
            <Layers className="h-3 w-3" />
            PORTFOLIO ANALYSIS
          </div>
          <h1 className="text-3xl font-bold text-white">Mutual Fund Overlap</h1>
          <p className="mt-1 text-sm text-white/40">
            Compare two mutual funds and find overlapping holdings
          </p>
        </div>

        {/* Fund Selection */}
        <div className="mb-8 grid gap-4 md:grid-cols-[1fr_auto_1fr]">
          {/* Fund 1 Selector */}
          <div className="relative">
            <label className="mb-2 block text-xs font-medium text-white/40">Fund 1</label>
            {fund1 ? (
              <div className="flex items-center justify-between rounded-xl border border-blue-500/20 bg-blue-500/[0.05] p-4">
                <div>
                  <div className="text-sm font-medium text-white">{fund1.name}</div>
                  <div className="text-xs text-white/40">{fund1.amc} · {fund1.category} · AUM: {fund1.aum}</div>
                </div>
                <button onClick={() => { setFund1(null); setShowResults(false); }} className="rounded-lg p-1 text-white/30 hover:text-white/60">
                  <X className="h-4 w-4" />
                </button>
              </div>
            ) : (
              <div className="relative">
                <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/30" />
                <input
                  type="text"
                  placeholder="Search mutual fund..."
                  value={search1}
                  onChange={(e) => { setSearch1(e.target.value); setShowDropdown1(true); }}
                  onFocus={() => setShowDropdown1(true)}
                  className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] py-3 pl-10 pr-4 text-sm text-white placeholder:text-white/30 outline-none focus:border-blue-500/30"
                />
                {showDropdown1 && search1 && (
                  <div className="absolute z-20 mt-1 max-h-60 w-full overflow-y-auto rounded-xl border border-white/[0.06] bg-[#0d0d1f] shadow-xl">
                    {filteredFunds1.map((f) => (
                      <button
                        key={f.id}
                        onClick={() => { setFund1(f); setSearch1(""); setShowDropdown1(false); }}
                        className="block w-full px-4 py-3 text-left hover:bg-white/[0.04] transition-colors"
                      >
                        <div className="text-sm text-white">{f.name}</div>
                        <div className="text-xs text-white/40">{f.amc} · {f.category} · 1Y: {f.returns1y}%</div>
                      </button>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>

          {/* VS Divider */}
          <div className="flex items-end justify-center pb-3">
            <div className="rounded-full border border-white/[0.08] bg-white/[0.03] px-4 py-2 text-xs font-bold text-white/30">
              VS
            </div>
          </div>

          {/* Fund 2 Selector */}
          <div className="relative">
            <label className="mb-2 block text-xs font-medium text-white/40">Fund 2</label>
            {fund2 ? (
              <div className="flex items-center justify-between rounded-xl border border-purple-500/20 bg-purple-500/[0.05] p-4">
                <div>
                  <div className="text-sm font-medium text-white">{fund2.name}</div>
                  <div className="text-xs text-white/40">{fund2.amc} · {fund2.category} · AUM: {fund2.aum}</div>
                </div>
                <button onClick={() => { setFund2(null); setShowResults(false); }} className="rounded-lg p-1 text-white/30 hover:text-white/60">
                  <X className="h-4 w-4" />
                </button>
              </div>
            ) : (
              <div className="relative">
                <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/30" />
                <input
                  type="text"
                  placeholder="Search mutual fund..."
                  value={search2}
                  onChange={(e) => { setSearch2(e.target.value); setShowDropdown2(true); }}
                  onFocus={() => setShowDropdown2(true)}
                  className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] py-3 pl-10 pr-4 text-sm text-white placeholder:text-white/30 outline-none focus:border-blue-500/30"
                />
                {showDropdown2 && search2 && (
                  <div className="absolute z-20 mt-1 max-h-60 w-full overflow-y-auto rounded-xl border border-white/[0.06] bg-[#0d0d1f] shadow-xl">
                    {filteredFunds2.map((f) => (
                      <button
                        key={f.id}
                        onClick={() => { setFund2(f); setSearch2(""); setShowDropdown2(false); }}
                        className="block w-full px-4 py-3 text-left hover:bg-white/[0.04] transition-colors"
                      >
                        <div className="text-sm text-white">{f.name}</div>
                        <div className="text-xs text-white/40">{f.amc} · {f.category} · 1Y: {f.returns1y}%</div>
                      </button>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Compare Button */}
        {fund1 && fund2 && !showResults && (
          <div className="mb-8 text-center">
            <button
              onClick={handleCompare}
              className="inline-flex items-center gap-2 rounded-full bg-gradient-to-r from-blue-500 to-violet-500 px-8 py-3 text-sm font-semibold text-white shadow-lg shadow-blue-500/20 hover:shadow-blue-500/30 transition-all"
            >
              <BarChart3 className="h-4 w-4" />
              Compare Funds
              <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        )}

        {/* Results */}
        {showResults && (
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            {/* Overlap Summary */}
            <div className="mb-8 grid grid-cols-2 gap-4 md:grid-cols-4">
              <div className="rounded-2xl border border-amber-500/10 bg-amber-500/[0.03] p-5 text-center">
                <div className="text-3xl font-bold text-amber-400">{overlapPercentage}%</div>
                <div className="mt-1 text-xs text-white/40">Portfolio Overlap</div>
              </div>
              <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] p-5 text-center">
                <div className="text-3xl font-bold text-white">{commonStocks}</div>
                <div className="mt-1 text-xs text-white/40">Common Stocks</div>
              </div>
              <div className="rounded-2xl border border-blue-500/10 bg-blue-500/[0.03] p-5 text-center">
                <div className="text-3xl font-bold text-blue-400">{uniqueToFund1}</div>
                <div className="mt-1 text-xs text-white/40">Unique to Fund 1</div>
              </div>
              <div className="rounded-2xl border border-purple-500/10 bg-purple-500/[0.03] p-5 text-center">
                <div className="text-3xl font-bold text-purple-400">{uniqueToFund2}</div>
                <div className="mt-1 text-xs text-white/40">Unique to Fund 2</div>
              </div>
            </div>

            {/* Warning */}
            {overlapPercentage > 50 && (
              <div className="mb-6 flex items-start gap-3 rounded-xl border border-amber-500/20 bg-amber-500/[0.05] p-4">
                <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-400" />
                <div>
                  <div className="text-sm font-medium text-amber-400">High Overlap Detected</div>
                  <div className="mt-0.5 text-xs text-white/50">
                    These funds have {overlapPercentage}% overlap. Investing in both may not provide sufficient diversification.
                    Consider replacing one with a fund from a different category.
                  </div>
                </div>
              </div>
            )}

            {/* Overlap Table */}
            <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
              <div className="border-b border-white/[0.06] px-6 py-4">
                <h3 className="font-semibold text-white">Common Holdings</h3>
                <p className="text-xs text-white/30">
                  Stocks held by both funds with their respective weights
                </p>
              </div>
              <div className="grid grid-cols-[1fr_100px_100px_1fr] gap-4 border-b border-white/[0.06] px-6 py-3 text-xs font-medium text-white/30">
                <div>Stock</div>
                <div className="text-center text-blue-400">{fund1?.name.split(" ")[0]}</div>
                <div className="text-center text-purple-400">{fund2?.name.split(" ")[0]}</div>
                <div>Overlap Weight</div>
              </div>
              {mockOverlap.map((h, i) => (
                <motion.div
                  key={h.symbol}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: i * 0.05 }}
                  className="grid grid-cols-[1fr_100px_100px_1fr] items-center gap-4 border-b border-white/[0.03] px-6 py-3 transition-colors hover:bg-white/[0.02]"
                >
                  <div>
                    <span className="text-sm font-medium text-white">{h.stock}</span>
                    <span className="ml-2 font-mono text-xs text-white/30">{h.symbol}</span>
                  </div>
                  <div className="text-center text-sm text-blue-400">{h.fund1Weight}%</div>
                  <div className="text-center text-sm text-purple-400">{h.fund2Weight}%</div>
                  <div className="flex items-center gap-2">
                    <div className="flex-1 h-2 rounded-full bg-white/[0.05]">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-blue-500 to-purple-500 opacity-60"
                        style={{ width: `${Math.min(h.fund1Weight, h.fund2Weight) * 10}%` }}
                      />
                    </div>
                    <span className="text-xs text-white/40 w-10 text-right">
                      {Math.min(h.fund1Weight, h.fund2Weight).toFixed(1)}%
                    </span>
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}

        {/* Empty State */}
        {!fund1 && !fund2 && (
          <div className="mt-12 text-center">
            <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-white/[0.03]">
              <Layers className="h-8 w-8 text-white/20" />
            </div>
            <h3 className="text-lg font-medium text-white/60">Compare Mutual Funds</h3>
            <p className="mx-auto mt-2 max-w-sm text-sm text-white/30">
              Select two mutual funds above to analyze their portfolio overlap and find common holdings
            </p>

            {/* Popular Comparisons */}
            <div className="mt-8">
              <div className="mb-4 text-xs font-medium text-white/30 uppercase tracking-wider">
                Popular Comparisons
              </div>
              <div className="flex flex-wrap justify-center gap-3">
                {[
                  ["Axis Bluechip", "Mirae Large Cap"],
                  ["SBI Bluechip", "ICICI Bluechip"],
                  ["PPFAS Flexi Cap", "Kotak Flexi Cap"],
                ].map(([a, b], i) => (
                  <button
                    key={i}
                    onClick={() => {
                      setFund1(mockFunds[i * 2]);
                      setFund2(mockFunds[i * 2 + 1]);
                    }}
                    className="rounded-xl border border-white/[0.06] bg-white/[0.02] px-4 py-2 text-xs text-white/40 transition-all hover:border-white/[0.1] hover:text-white/60"
                  >
                    {a} vs {b}
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
