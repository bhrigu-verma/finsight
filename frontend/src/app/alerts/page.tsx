"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Bell,
  BellRing,
  Plus,
  X,
  TrendingUp,
  TrendingDown,
  Activity,
  Volume2,
  AlertTriangle,
  Check,
  Trash2,
  ChevronDown,
  Search,
  Filter,
  ToggleLeft,
  ToggleRight,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import { GradientText } from "@/components/ui/gradient-text";

type AlertType = "price_above" | "price_below" | "volume_spike" | "rsi" | "red_flag" | "earnings";
type AlertStatus = "active" | "triggered" | "paused";

interface Alert {
  id: string;
  symbol: string;
  companyName: string;
  type: AlertType;
  condition: string;
  value: string;
  status: AlertStatus;
  createdAt: string;
  triggeredAt?: string;
  currentValue?: string;
}

const alertTypeConfig: Record<AlertType, { label: string; icon: React.ReactNode; color: string }> = {
  price_above: { label: "Price Above", icon: <TrendingUp className="h-3.5 w-3.5" />, color: "emerald" },
  price_below: { label: "Price Below", icon: <TrendingDown className="h-3.5 w-3.5" />, color: "red" },
  volume_spike: { label: "Volume Spike", icon: <Volume2 className="h-3.5 w-3.5" />, color: "blue" },
  rsi: { label: "RSI Alert", icon: <Activity className="h-3.5 w-3.5" />, color: "purple" },
  red_flag: { label: "Red Flag", icon: <AlertTriangle className="h-3.5 w-3.5" />, color: "amber" },
  earnings: { label: "Earnings", icon: <Bell className="h-3.5 w-3.5" />, color: "cyan" },
};

const mockAlerts: Alert[] = [
  { id: "1", symbol: "RELIANCE", companyName: "Reliance Industries", type: "price_above", condition: "Price crosses above", value: "₹3,000", status: "active", createdAt: "2024-02-10", currentValue: "₹2,872.50" },
  { id: "2", symbol: "TCS", companyName: "Tata Consultancy Services", type: "price_below", condition: "Price drops below", value: "₹3,800", status: "triggered", createdAt: "2024-02-08", triggeredAt: "2024-02-12 14:32", currentValue: "₹3,765.20" },
  { id: "3", symbol: "HDFCBANK", companyName: "HDFC Bank", type: "volume_spike", condition: "Volume exceeds 2x avg", value: "2x Average", status: "active", createdAt: "2024-02-09", currentValue: "1.2x" },
  { id: "4", symbol: "INFY", companyName: "Infosys", type: "rsi", condition: "RSI crosses below", value: "30 (Oversold)", status: "paused", createdAt: "2024-02-07", currentValue: "42.5" },
  { id: "5", symbol: "TATAMOTORS", companyName: "Tata Motors", type: "red_flag", condition: "Promoter pledge increase", value: "Any change", status: "triggered", createdAt: "2024-02-05", triggeredAt: "2024-02-11 09:15" },
  { id: "6", symbol: "WIPRO", companyName: "Wipro Ltd", type: "earnings", condition: "Earnings announcement", value: "Q3 FY24", status: "active", createdAt: "2024-02-01", currentValue: "Jan 17" },
  { id: "7", symbol: "SBIN", companyName: "State Bank of India", type: "price_above", condition: "Price crosses above", value: "₹800", status: "active", createdAt: "2024-02-11", currentValue: "₹762.30" },
  { id: "8", symbol: "BAJFINANCE", companyName: "Bajaj Finance", type: "volume_spike", condition: "Volume exceeds 3x avg", value: "3x Average", status: "triggered", createdAt: "2024-02-06", triggeredAt: "2024-02-13 11:45", currentValue: "3.8x" },
];

export default function AlertsPage() {
  const [alerts, setAlerts] = useState(mockAlerts);
  const [filter, setFilter] = useState<"all" | AlertStatus>("all");
  const [showCreate, setShowCreate] = useState(false);
  const [search, setSearch] = useState("");

  const filtered = alerts.filter((a) => {
    const matchFilter = filter === "all" || a.status === filter;
    const matchSearch = a.symbol.toLowerCase().includes(search.toLowerCase()) ||
      a.companyName.toLowerCase().includes(search.toLowerCase());
    return matchFilter && matchSearch;
  });

  const stats = {
    active: alerts.filter((a) => a.status === "active").length,
    triggered: alerts.filter((a) => a.status === "triggered").length,
    paused: alerts.filter((a) => a.status === "paused").length,
  };

  const togglePause = (id: string) => {
    setAlerts((prev) =>
      prev.map((a) =>
        a.id === id
          ? { ...a, status: a.status === "paused" ? "active" : "paused" as AlertStatus }
          : a
      )
    );
  };

  const deleteAlert = (id: string) => {
    setAlerts((prev) => prev.filter((a) => a.id !== id));
  };

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-6xl px-4 py-8">
        {/* Header */}
        <div className="mb-8 flex items-start justify-between">
          <div>
            <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-amber-500/20 bg-amber-500/5 px-3 py-1 text-xs font-medium text-amber-400">
              <BellRing className="h-3 w-3" />
              SMART ALERTS
            </div>
            <h1 className="text-3xl font-bold text-white">
              Alerts & Notifications
            </h1>
            <p className="mt-1 text-sm text-white/40">
              Set custom alerts for price, volume, RSI, red flags, and earnings
            </p>
          </div>
          <button
            onClick={() => setShowCreate(!showCreate)}
            className="flex items-center gap-2 rounded-xl bg-gradient-to-r from-blue-500 to-violet-500 px-4 py-2.5 text-sm font-medium text-white transition-all hover:scale-105 hover:shadow-lg hover:shadow-blue-500/25"
          >
            <Plus className="h-4 w-4" />
            Create Alert
          </button>
        </div>

        {/* Stats */}
        <div className="mb-6 grid grid-cols-3 gap-4">
          <div className="rounded-xl border border-emerald-500/10 bg-emerald-500/[0.03] p-4">
            <div className="text-xs text-emerald-400/60">Active</div>
            <div className="mt-1 text-2xl font-bold text-emerald-400">{stats.active}</div>
          </div>
          <div className="rounded-xl border border-amber-500/10 bg-amber-500/[0.03] p-4">
            <div className="text-xs text-amber-400/60">Triggered</div>
            <div className="mt-1 text-2xl font-bold text-amber-400">{stats.triggered}</div>
          </div>
          <div className="rounded-xl border border-white/[0.06] bg-white/[0.02] p-4">
            <div className="text-xs text-white/30">Paused</div>
            <div className="mt-1 text-2xl font-bold text-white/40">{stats.paused}</div>
          </div>
        </div>

        {/* Create Alert Panel */}
        <AnimatePresence>
          {showCreate && (
            <motion.div
              initial={{ height: 0, opacity: 0 }}
              animate={{ height: "auto", opacity: 1 }}
              exit={{ height: 0, opacity: 0 }}
              className="mb-6 overflow-hidden"
            >
              <div className="rounded-2xl border border-blue-500/10 bg-blue-500/[0.02] p-6">
                <h3 className="mb-4 text-sm font-semibold text-white">New Alert</h3>
                <div className="grid grid-cols-1 gap-4 md:grid-cols-4">
                  <div>
                    <label className="mb-1.5 block text-xs text-white/30">Symbol</label>
                    <input
                      placeholder="e.g. RELIANCE"
                      className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] px-3 py-2.5 text-sm text-white placeholder:text-white/20 outline-none focus:border-blue-500/30"
                    />
                  </div>
                  <div>
                    <label className="mb-1.5 block text-xs text-white/30">Alert Type</label>
                    <select className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] px-3 py-2.5 text-sm text-white outline-none focus:border-blue-500/30 appearance-none">
                      {Object.entries(alertTypeConfig).map(([key, val]) => (
                        <option key={key} value={key}>{val.label}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="mb-1.5 block text-xs text-white/30">Value</label>
                    <input
                      placeholder="e.g. 3000"
                      className="w-full rounded-xl border border-white/[0.06] bg-white/[0.02] px-3 py-2.5 text-sm text-white placeholder:text-white/20 outline-none focus:border-blue-500/30"
                    />
                  </div>
                  <div className="flex items-end">
                    <button className="w-full rounded-xl bg-blue-500 px-4 py-2.5 text-sm font-medium text-white transition-colors hover:bg-blue-600">
                      Add Alert
                    </button>
                  </div>
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Filters & Search */}
        <div className="mb-4 flex items-center gap-4">
          <div className="flex gap-2">
            {(["all", "active", "triggered", "paused"] as const).map((f) => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={`rounded-xl px-3 py-2 text-xs font-medium capitalize transition-all border ${
                  filter === f
                    ? "border-blue-500/20 bg-blue-500/10 text-blue-400"
                    : "border-white/[0.06] bg-white/[0.02] text-white/40 hover:text-white/60"
                }`}
              >
                {f} {f !== "all" && `(${stats[f as AlertStatus]})`}
              </button>
            ))}
          </div>
          <div className="ml-auto flex items-center gap-2 rounded-xl border border-white/[0.06] bg-white/[0.02] px-3 py-2">
            <Search className="h-3.5 w-3.5 text-white/20" />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search alerts..."
              className="bg-transparent text-sm text-white placeholder:text-white/20 outline-none w-40"
            />
          </div>
        </div>

        {/* Alerts List */}
        <div className="space-y-3">
          {filtered.map((alert, i) => {
            const config = alertTypeConfig[alert.type];
            const colorMap: Record<string, string> = {
              emerald: "border-emerald-500/10 bg-emerald-500/5 text-emerald-400",
              red: "border-red-500/10 bg-red-500/5 text-red-400",
              blue: "border-blue-500/10 bg-blue-500/5 text-blue-400",
              purple: "border-purple-500/10 bg-purple-500/5 text-purple-400",
              amber: "border-amber-500/10 bg-amber-500/5 text-amber-400",
              cyan: "border-cyan-500/10 bg-cyan-500/5 text-cyan-400",
            };

            return (
              <motion.div
                key={alert.id}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}
                className={`group rounded-xl border p-4 transition-all ${
                  alert.status === "triggered"
                    ? "border-amber-500/20 bg-amber-500/[0.03]"
                    : alert.status === "paused"
                    ? "border-white/[0.04] bg-white/[0.01] opacity-60"
                    : "border-white/[0.06] bg-white/[0.02] hover:border-white/[0.1]"
                }`}
              >
                <div className="flex items-center gap-4">
                  {/* Type Badge */}
                  <div className={`flex h-10 w-10 items-center justify-center rounded-xl border ${colorMap[config.color]}`}>
                    {config.icon}
                  </div>

                  {/* Info */}
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <span className="font-mono text-sm font-bold text-white">{alert.symbol}</span>
                      <span className="text-xs text-white/30">{alert.companyName}</span>
                      {alert.status === "triggered" && (
                        <span className="flex items-center gap-1 rounded-full bg-amber-500/10 px-2 py-0.5 text-[10px] font-medium text-amber-400">
                          <BellRing className="h-2.5 w-2.5" />
                          Triggered
                        </span>
                      )}
                    </div>
                    <div className="mt-0.5 text-xs text-white/40">
                      {alert.condition}: <span className="text-white/60">{alert.value}</span>
                      {alert.currentValue && (
                        <span className="ml-2 text-white/20">
                          (Current: {alert.currentValue})
                        </span>
                      )}
                    </div>
                    {alert.triggeredAt && (
                      <div className="mt-0.5 text-[10px] text-amber-400/50">
                        Triggered at {alert.triggeredAt}
                      </div>
                    )}
                  </div>

                  {/* Actions */}
                  <div className="flex items-center gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                    <button
                      onClick={() => togglePause(alert.id)}
                      className="rounded-lg p-2 text-white/30 hover:bg-white/[0.05] hover:text-white/60"
                      title={alert.status === "paused" ? "Resume" : "Pause"}
                    >
                      {alert.status === "paused" ? (
                        <ToggleLeft className="h-4 w-4" />
                      ) : (
                        <ToggleRight className="h-4 w-4" />
                      )}
                    </button>
                    <button
                      onClick={() => deleteAlert(alert.id)}
                      className="rounded-lg p-2 text-white/30 hover:bg-red-500/10 hover:text-red-400"
                      title="Delete"
                    >
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </div>

                  {/* Status Indicator */}
                  <div className={`h-2 w-2 rounded-full ${
                    alert.status === "active" ? "bg-emerald-400 animate-pulse" :
                    alert.status === "triggered" ? "bg-amber-400" : "bg-white/20"
                  }`} />
                </div>
              </motion.div>
            );
          })}
        </div>

        {filtered.length === 0 && (
          <div className="py-20 text-center">
            <Bell className="mx-auto h-12 w-12 text-white/10" />
            <p className="mt-4 text-sm text-white/30">No alerts found</p>
          </div>
        )}
      </div>
    </div>
  );
}
