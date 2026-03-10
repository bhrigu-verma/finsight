"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Eye,
  TrendingUp,
  TrendingDown,
  Search,
  Filter,
  ArrowUpRight,
  ArrowDownRight,
  Users,
  IndianRupee,
  Calendar,
  AlertTriangle,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import Link from "next/link";

type TradeType = "buy" | "sell";
type DealType = "sast" | "bulk" | "block";

interface InsiderTrade {
  id: string;
  company: string;
  symbol: string;
  acquirer: string;
  acquirerCategory: string;
  tradeType: TradeType;
  dealType: DealType;
  quantity: number;
  price: number;
  totalValue: number;
  date: string;
  holdingBefore: number;
  holdingAfter: number;
  isSignificant: boolean;
}

const mockTrades: InsiderTrade[] = [
  {
    id: "1",
    company: "Infosys Limited",
    symbol: "INFY",
    acquirer: "Nilanjan Roy (CFO)",
    acquirerCategory: "KMP",
    tradeType: "sell",
    dealType: "sast",
    quantity: 50000,
    price: 1885.50,
    totalValue: 94275000,
    date: "Feb 12, 2025",
    holdingBefore: 0.015,
    holdingAfter: 0.012,
    isSignificant: true,
  },
  {
    id: "2",
    company: "HDFC Bank",
    symbol: "HDFCBANK",
    acquirer: "Promoter Group Entity",
    acquirerCategory: "Promoter",
    tradeType: "buy",
    dealType: "sast",
    quantity: 200000,
    price: 1715.20,
    totalValue: 343040000,
    date: "Feb 11, 2025",
    holdingBefore: 25.82,
    holdingAfter: 25.85,
    isSignificant: true,
  },
  {
    id: "3",
    company: "Tata Motors",
    symbol: "TATAMOTORS",
    acquirer: "Goldman Sachs Singapore",
    acquirerCategory: "FII",
    tradeType: "buy",
    dealType: "bulk",
    quantity: 1500000,
    price: 982.30,
    totalValue: 1473450000,
    date: "Feb 11, 2025",
    holdingBefore: 2.1,
    holdingAfter: 2.55,
    isSignificant: true,
  },
  {
    id: "4",
    company: "Sun Pharma",
    symbol: "SUNPHARMA",
    acquirer: "Dilip Shanghvi (Promoter)",
    acquirerCategory: "Promoter",
    tradeType: "buy",
    dealType: "sast",
    quantity: 100000,
    price: 1710.00,
    totalValue: 171000000,
    date: "Feb 10, 2025",
    holdingBefore: 54.48,
    holdingAfter: 54.52,
    isSignificant: false,
  },
  {
    id: "5",
    company: "Adani Enterprises",
    symbol: "ADANIENT",
    acquirer: "GQG Partners LLC",
    acquirerCategory: "FII",
    tradeType: "sell",
    dealType: "block",
    quantity: 3000000,
    price: 3145.80,
    totalValue: 9437400000,
    date: "Feb 9, 2025",
    holdingBefore: 4.82,
    holdingAfter: 3.98,
    isSignificant: true,
  },
  {
    id: "6",
    company: "Wipro",
    symbol: "WIPRO",
    acquirer: "Azim Premji Trust",
    acquirerCategory: "Promoter",
    tradeType: "sell",
    dealType: "bulk",
    quantity: 800000,
    price: 562.40,
    totalValue: 449920000,
    date: "Feb 8, 2025",
    holdingBefore: 72.95,
    holdingAfter: 72.88,
    isSignificant: false,
  },
  {
    id: "7",
    company: "Reliance Industries",
    symbol: "RELIANCE",
    acquirer: "Mukesh Ambani (Promoter)",
    acquirerCategory: "Promoter",
    tradeType: "buy",
    dealType: "sast",
    quantity: 50000,
    price: 2920.00,
    totalValue: 146000000,
    date: "Feb 7, 2025",
    holdingBefore: 50.31,
    holdingAfter: 50.32,
    isSignificant: false,
  },
  {
    id: "8",
    company: "Bajaj Finance",
    symbol: "BAJFINANCE",
    acquirer: "Sanjiv Bajaj (MD)",
    acquirerCategory: "KMP",
    tradeType: "buy",
    dealType: "sast",
    quantity: 25000,
    price: 7380.50,
    totalValue: 184512500,
    date: "Feb 6, 2025",
    holdingBefore: 0.08,
    holdingAfter: 0.12,
    isSignificant: false,
  },
];

function formatValue(value: number): string {
  if (value >= 10000000000) return `₹${(value / 10000000000).toFixed(1)}K Cr`;
  if (value >= 10000000) return `₹${(value / 10000000).toFixed(1)} Cr`;
  if (value >= 100000) return `₹${(value / 100000).toFixed(1)} L`;
  return `₹${value.toLocaleString("en-IN")}`;
}

function formatQty(qty: number): string {
  if (qty >= 1000000) return `${(qty / 1000000).toFixed(1)}M`;
  if (qty >= 1000) return `${(qty / 1000).toFixed(0)}K`;
  return qty.toString();
}

const dealTypeLabels: Record<DealType, { label: string; color: string }> = {
  sast: { label: "SAST", color: "text-blue-400 bg-blue-500/10" },
  bulk: { label: "Bulk Deal", color: "text-purple-400 bg-purple-500/10" },
  block: { label: "Block Deal", color: "text-orange-400 bg-orange-500/10" },
};

export default function InsiderTradesPage() {
  const [tradeFilter, setTradeFilter] = useState<"all" | TradeType>("all");
  const [dealFilter, setDealFilter] = useState<"all" | DealType>("all");
  const [searchQuery, setSearchQuery] = useState("");

  const filteredTrades = mockTrades.filter((t) => {
    const matchesTrade = tradeFilter === "all" || t.tradeType === tradeFilter;
    const matchesDeal = dealFilter === "all" || t.dealType === dealFilter;
    const matchesSearch =
      t.company.toLowerCase().includes(searchQuery.toLowerCase()) ||
      t.symbol.toLowerCase().includes(searchQuery.toLowerCase()) ||
      t.acquirer.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesTrade && matchesDeal && matchesSearch;
  });

  const totalBuyValue = mockTrades
    .filter((t) => t.tradeType === "buy")
    .reduce((s, t) => s + t.totalValue, 0);
  const totalSellValue = mockTrades
    .filter((t) => t.tradeType === "sell")
    .reduce((s, t) => s + t.totalValue, 0);

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-7xl px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-rose-500/20 bg-rose-500/5 px-3 py-1 text-xs font-medium text-rose-400">
            <Eye className="h-3 w-3" />
            SMART MONEY TRACKING
          </div>
          <h1 className="text-3xl font-bold text-white">Insider Trades</h1>
          <p className="mt-1 text-sm text-white/40">
            Track SAST disclosures, bulk deals, and block deals. Follow the smart money.
          </p>
        </div>

        {/* Summary Stats */}
        <div className="mb-8 grid grid-cols-2 gap-4 md:grid-cols-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-2xl border border-emerald-500/10 bg-emerald-500/[0.03] p-5"
          >
            <div className="flex items-center gap-2 text-xs text-white/40">
              <ArrowUpRight className="h-3 w-3 text-emerald-400" />
              Net Insider Buying
            </div>
            <div className="mt-2 text-2xl font-bold text-emerald-400">
              {formatValue(totalBuyValue)}
            </div>
            <div className="mt-1 text-[10px] text-white/30">Last 7 days</div>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="rounded-2xl border border-red-500/10 bg-red-500/[0.03] p-5"
          >
            <div className="flex items-center gap-2 text-xs text-white/40">
              <ArrowDownRight className="h-3 w-3 text-red-400" />
              Net Insider Selling
            </div>
            <div className="mt-2 text-2xl font-bold text-red-400">
              {formatValue(totalSellValue)}
            </div>
            <div className="mt-1 text-[10px] text-white/30">Last 7 days</div>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="rounded-2xl border border-white/[0.06] bg-white/[0.02] p-5"
          >
            <div className="flex items-center gap-2 text-xs text-white/40">
              <Users className="h-3 w-3" />
              Promoter Trades
            </div>
            <div className="mt-2 text-2xl font-bold text-white">
              {mockTrades.filter((t) => t.acquirerCategory === "Promoter").length}
            </div>
            <div className="mt-1 text-[10px] text-white/30">Last 7 days</div>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="rounded-2xl border border-amber-500/10 bg-amber-500/[0.03] p-5"
          >
            <div className="flex items-center gap-2 text-xs text-white/40">
              <AlertTriangle className="h-3 w-3 text-amber-400" />
              Significant Trades
            </div>
            <div className="mt-2 text-2xl font-bold text-amber-400">
              {mockTrades.filter((t) => t.isSignificant).length}
            </div>
            <div className="mt-1 text-[10px] text-white/30">Unusual activity</div>
          </motion.div>
        </div>

        {/* Filters */}
        <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex flex-wrap gap-2">
            {(["all", "buy", "sell"] as const).map((f) => (
              <button
                key={f}
                onClick={() => setTradeFilter(f)}
                className={`rounded-xl px-4 py-2 text-xs font-medium transition-all border ${
                  tradeFilter === f
                    ? f === "buy"
                      ? "border-emerald-500/20 bg-emerald-500/10 text-emerald-400"
                      : f === "sell"
                      ? "border-red-500/20 bg-red-500/10 text-red-400"
                      : "border-blue-500/20 bg-blue-500/10 text-blue-400"
                    : "border-white/[0.06] bg-white/[0.02] text-white/40 hover:text-white/60"
                }`}
              >
                {f === "all" ? "All Trades" : f === "buy" ? "🟢 Buys" : "🔴 Sells"}
              </button>
            ))}
            <div className="h-6 w-px bg-white/10 mx-1 self-center" />
            {(["all", "sast", "bulk", "block"] as const).map((f) => (
              <button
                key={f}
                onClick={() => setDealFilter(f)}
                className={`rounded-xl px-3 py-2 text-xs font-medium transition-all border ${
                  dealFilter === f
                    ? "border-blue-500/20 bg-blue-500/10 text-blue-400"
                    : "border-white/[0.06] bg-white/[0.02] text-white/40 hover:text-white/60"
                }`}
              >
                {f === "all" ? "All Types" : dealTypeLabels[f].label}
              </button>
            ))}
          </div>
          <div className="relative">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/30" />
            <input
              type="text"
              placeholder="Search company or insider..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="rounded-xl border border-white/[0.06] bg-white/[0.02] py-2 pl-10 pr-4 text-sm text-white placeholder:text-white/30 outline-none focus:border-blue-500/30 w-72"
            />
          </div>
        </div>

        {/* Trades List */}
        <div className="space-y-3">
          {filteredTrades.map((trade, i) => {
            const dtl = dealTypeLabels[trade.dealType];
            return (
              <motion.div
                key={trade.id}
                initial={{ opacity: 0, y: 15 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}
                className={`rounded-2xl border p-5 transition-colors hover:bg-white/[0.02] ${
                  trade.tradeType === "buy"
                    ? "border-emerald-500/10"
                    : "border-red-500/10"
                } bg-white/[0.01]`}
              >
                <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
                  <div className="flex items-start gap-3">
                    <div
                      className={`mt-0.5 rounded-lg p-2 ${
                        trade.tradeType === "buy"
                          ? "bg-emerald-500/10"
                          : "bg-red-500/10"
                      }`}
                    >
                      {trade.tradeType === "buy" ? (
                        <ArrowUpRight className="h-4 w-4 text-emerald-400" />
                      ) : (
                        <ArrowDownRight className="h-4 w-4 text-red-400" />
                      )}
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <Link
                          href={`/company/${trade.symbol}`}
                          className="font-semibold text-white hover:text-blue-400 transition-colors"
                        >
                          {trade.company}
                        </Link>
                        <span className="font-mono text-xs text-white/40">{trade.symbol}</span>
                        <span className={`rounded-full px-2 py-0.5 text-[10px] font-medium ${dtl.color}`}>
                          {dtl.label}
                        </span>
                        {trade.isSignificant && (
                          <span className="rounded-full bg-amber-500/10 px-2 py-0.5 text-[10px] font-medium text-amber-400">
                            ⚡ Significant
                          </span>
                        )}
                      </div>
                      <div className="mt-1 text-sm text-white/50">{trade.acquirer}</div>
                      <div className="mt-0.5 text-xs text-white/30">
                        {trade.acquirerCategory} · {trade.date}
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center gap-8">
                    <div className="text-right">
                      <div className="text-xs text-white/30">Quantity</div>
                      <div className="text-sm font-medium text-white">{formatQty(trade.quantity)}</div>
                    </div>
                    <div className="text-right">
                      <div className="text-xs text-white/30">Price</div>
                      <div className="text-sm font-medium text-white">₹{trade.price.toFixed(2)}</div>
                    </div>
                    <div className="text-right">
                      <div className="text-xs text-white/30">Value</div>
                      <div className={`text-sm font-bold ${trade.tradeType === "buy" ? "text-emerald-400" : "text-red-400"}`}>
                        {formatValue(trade.totalValue)}
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-xs text-white/30">Holding Change</div>
                      <div className="text-sm font-medium text-white/60">
                        {trade.holdingBefore.toFixed(2)}% → {trade.holdingAfter.toFixed(2)}%
                      </div>
                    </div>
                  </div>
                </div>
              </motion.div>
            );
          })}

          {filteredTrades.length === 0 && (
            <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] py-16 text-center text-sm text-white/30">
              No trades found matching your filters
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
