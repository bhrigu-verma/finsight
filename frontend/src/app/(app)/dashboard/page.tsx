"use client";

import { useMarketOverview, useFiiDii, useMarketMovers } from "@/hooks/use-market";
import { FiiDiiChart } from "@/components/charts/market-charts";
import { PageSkeleton, StockCardSkeleton } from "@/components/shared/loading";
import {
  TrendingUp,
  TrendingDown,
  BarChart3,
  Activity,
  IndianRupee,
  ArrowUpRight,
  ArrowDownRight,
  Newspaper,
  Clock,
  Grid3X3,
  Eye,
  Rocket,
  Layers,
  Users,
  ExternalLink,
  Sparkles,
} from "lucide-react";
import { formatIndianNumber, formatPercent, gainLossColor } from "@/lib/utils";
import { useNews } from "@/hooks/use-research";
import { timeAgo, truncate } from "@/lib/utils";
import Link from "next/link";
import { motion } from "framer-motion";

const quickActions = [
  { href: "/screener", label: "Stock Screener", icon: Activity, color: "blue" },
  { href: "/watchlist", label: "My Watchlist", icon: Eye, color: "emerald" },
  { href: "/heatmap", label: "Market Heatmap", icon: Grid3X3, color: "purple" },
  { href: "/options", label: "Options Chain", icon: Layers, color: "cyan" },
  { href: "/ipo", label: "IPO Tracker", icon: Rocket, color: "amber" },
  { href: "/insider-trades", label: "Insider Trades", icon: Users, color: "rose" },
];

const sectorPerf = [
  { name: "IT", change: 1.8 },
  { name: "Banking", change: -0.4 },
  { name: "Pharma", change: 2.1 },
  { name: "Auto", change: 0.9 },
  { name: "FMCG", change: -0.2 },
  { name: "Metal", change: -1.5 },
  { name: "Energy", change: 0.6 },
  { name: "Realty", change: 3.2 },
];

export default function DashboardPage() {
  const { data: overview, isLoading: overviewLoading } = useMarketOverview();
  const { data: fiiDii, isLoading: fiiDiiLoading } = useFiiDii();
  const { data: gainers } = useMarketMovers("gainers");
  const { data: losers } = useMarketMovers("losers");
  const { data: news } = useNews(undefined, 8);

  if (overviewLoading) return <PageSkeleton />;

  const indices = overview?.indices || [];
  const nifty = indices.find((i: any) => i.name?.includes("NIFTY 50")) || indices[0];
  const sensex = indices.find((i: any) => i.name?.includes("SENSEX")) || indices[1];
  const bankNifty = indices.find((i: any) => i.name?.includes("BANK")) || indices[2];

  const indexCards = [
    { label: "NIFTY 50", data: nifty, color: "blue" },
    { label: "SENSEX", data: sensex, color: "purple" },
    { label: "BANK NIFTY", data: bankNifty, color: "cyan" },
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Market Dashboard</h1>
          <p className="mt-0.5 text-sm text-white/40">
            {overview?.market_status === "open" ? (
              <span className="flex items-center gap-1.5">
                <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" />
                <span className="text-emerald-400">Markets Open</span>
              </span>
            ) : (
              <span className="flex items-center gap-1.5">
                <span className="h-2 w-2 rounded-full bg-white/20" />
                Markets Closed
              </span>
            )}
          </p>
        </div>
        <div className="flex items-center gap-2">
          <Link
            href="/research"
            className="flex items-center gap-2 rounded-xl bg-gradient-to-r from-blue-500 to-violet-500 px-4 py-2 text-sm font-medium text-white transition-all hover:scale-105 hover:shadow-lg hover:shadow-blue-500/25"
          >
            <Sparkles className="h-3.5 w-3.5" />
            AI Research
          </Link>
        </div>
      </div>

      {/* Index Cards */}
      <div className="grid grid-cols-1 gap-4 md:grid-cols-3 lg:grid-cols-4">
        {indexCards.map(({ label, data, color }, i) =>
          data ? (
            <motion.div
              key={label}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.05 }}
              className="group relative overflow-hidden rounded-2xl border border-white/[0.06] bg-white/[0.02] p-5 transition-all hover:border-white/[0.12]"
            >
              <div className={`absolute -top-12 -right-12 h-24 w-24 rounded-full bg-${color}-500/5 blur-2xl transition-all group-hover:bg-${color}-500/10`} />
              <div className="relative">
                <div className="text-xs font-medium text-white/40">{label}</div>
                <div className="mt-1 text-2xl font-bold text-white">
                  {data.last?.toLocaleString("en-IN") || "—"}
                </div>
                <div className="mt-2 flex items-center gap-1.5">
                  {(data.percent_change || 0) >= 0 ? (
                    <ArrowUpRight className="h-3.5 w-3.5 text-emerald-400" />
                  ) : (
                    <ArrowDownRight className="h-3.5 w-3.5 text-red-400" />
                  )}
                  <span
                    className={`text-sm font-medium ${
                      (data.percent_change || 0) >= 0
                        ? "text-emerald-400"
                        : "text-red-400"
                    }`}
                  >
                    {formatPercent(data.percent_change || 0)}
                  </span>
                  <span className="text-xs text-white/20">
                    ({(data.change || 0) >= 0 ? "+" : ""}
                    {data.change?.toFixed(2) || "0"})
                  </span>
                </div>
              </div>
            </motion.div>
          ) : null
        )}

        {/* FII Flow Card */}
        {fiiDii && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.15 }}
            className="group relative overflow-hidden rounded-2xl border border-white/[0.06] bg-white/[0.02] p-5 transition-all hover:border-white/[0.12]"
          >
            <div className="absolute -top-12 -right-12 h-24 w-24 rounded-full bg-amber-500/5 blur-2xl" />
            <div className="relative">
              <div className="text-xs font-medium text-white/40">FII Net Flow</div>
              <div className="mt-1 text-2xl font-bold text-white">
                {formatIndianNumber(fiiDii.fii_net || 0)}
              </div>
              <div className="mt-2">
                <span
                  className={`inline-flex items-center gap-1 rounded-full px-2 py-0.5 text-xs font-medium ${
                    (fiiDii.fii_net || 0) >= 0
                      ? "bg-emerald-500/10 text-emerald-400"
                      : "bg-red-500/10 text-red-400"
                  }`}
                >
                  {fiiDii.signal || "No Signal"}
                </span>
              </div>
            </div>
          </motion.div>
        )}
      </div>

      {/* Quick Actions */}
      <div>
        <h2 className="mb-3 text-sm font-semibold text-white/30 uppercase tracking-wider">Quick Actions</h2>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
          {quickActions.map((action, i) => {
            const Icon = action.icon;
            return (
              <Link
                key={action.href}
                href={action.href}
                className="group rounded-xl border border-white/[0.06] bg-white/[0.02] p-4 text-center transition-all hover:border-white/[0.12] hover:bg-white/[0.04]"
              >
                <Icon className="mx-auto h-5 w-5 text-white/30 transition-colors group-hover:text-white/60" />
                <div className="mt-2 text-xs font-medium text-white/40 group-hover:text-white/70">
                  {action.label}
                </div>
              </Link>
            );
          })}
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        {/* Market Movers */}
        <div className="lg:col-span-2 space-y-6">
          {/* Gainers */}
          <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
            <div className="flex items-center justify-between border-b border-white/[0.06] px-5 py-3">
              <div className="flex items-center gap-2">
                <TrendingUp className="h-4 w-4 text-emerald-400" />
                <h3 className="text-sm font-semibold text-white">Top Gainers</h3>
              </div>
              <Link href="/screener" className="text-xs text-white/30 hover:text-white/60 transition-colors">
                View all →
              </Link>
            </div>
            <div className="divide-y divide-white/[0.03]">
              {gainers?.slice(0, 5).map((stock: any) => (
                <Link
                  key={stock.symbol}
                  href={`/company/${stock.symbol}`}
                  className="flex items-center justify-between px-5 py-3 transition-colors hover:bg-white/[0.02]"
                >
                  <div>
                    <div className="font-mono text-sm font-medium text-white">{stock.symbol}</div>
                    <div className="text-xs text-white/30">{truncate(stock.name || stock.symbol, 25)}</div>
                  </div>
                  <div className="text-right">
                    <div className="text-sm font-medium text-white">
                      ₹{(stock.price || stock.last_price || 0).toLocaleString("en-IN")}
                    </div>
                    <div className="flex items-center justify-end gap-1 text-xs text-emerald-400">
                      <ArrowUpRight className="h-3 w-3" />
                      {formatPercent(stock.change_percent || stock.percent_change || 0)}
                    </div>
                  </div>
                </Link>
              )) || [...Array(5)].map((_, i) => (
                <div key={i} className="h-14 animate-pulse bg-white/[0.02]" />
              ))}
            </div>
          </div>

          {/* Losers */}
          <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
            <div className="flex items-center justify-between border-b border-white/[0.06] px-5 py-3">
              <div className="flex items-center gap-2">
                <TrendingDown className="h-4 w-4 text-red-400" />
                <h3 className="text-sm font-semibold text-white">Top Losers</h3>
              </div>
              <Link href="/screener" className="text-xs text-white/30 hover:text-white/60 transition-colors">
                View all →
              </Link>
            </div>
            <div className="divide-y divide-white/[0.03]">
              {losers?.slice(0, 5).map((stock: any) => (
                <Link
                  key={stock.symbol}
                  href={`/company/${stock.symbol}`}
                  className="flex items-center justify-between px-5 py-3 transition-colors hover:bg-white/[0.02]"
                >
                  <div>
                    <div className="font-mono text-sm font-medium text-white">{stock.symbol}</div>
                    <div className="text-xs text-white/30">{truncate(stock.name || stock.symbol, 25)}</div>
                  </div>
                  <div className="text-right">
                    <div className="text-sm font-medium text-white">
                      ₹{(stock.price || stock.last_price || 0).toLocaleString("en-IN")}
                    </div>
                    <div className="flex items-center justify-end gap-1 text-xs text-red-400">
                      <ArrowDownRight className="h-3 w-3" />
                      {formatPercent(stock.change_percent || stock.percent_change || 0)}
                    </div>
                  </div>
                </Link>
              )) || [...Array(5)].map((_, i) => (
                <div key={i} className="h-14 animate-pulse bg-white/[0.02]" />
              ))}
            </div>
          </div>
        </div>

        {/* Sidebar */}
        <div className="space-y-6">
          {/* FII/DII */}
          <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
            <div className="flex items-center gap-2 border-b border-white/[0.06] px-5 py-3">
              <BarChart3 className="h-4 w-4 text-blue-400" />
              <h3 className="text-sm font-semibold text-white">FII / DII Activity</h3>
            </div>
            <div className="p-5">
              {fiiDii ? (
                <>
                  <FiiDiiChart data={fiiDii} />
                  <div className="mt-4 flex items-center justify-center">
                    <span
                      className={`inline-flex items-center rounded-full px-3 py-1 text-xs font-medium ${
                        fiiDii.signal?.includes("bullish")
                          ? "bg-emerald-500/10 text-emerald-400"
                          : "bg-red-500/10 text-red-400"
                      }`}
                    >
                      {fiiDii.signal || "No Signal"}
                    </span>
                  </div>
                </>
              ) : (
                <div className="flex h-48 items-center justify-center text-sm text-white/20">
                  Loading FII/DII data…
                </div>
              )}
            </div>
          </div>

          {/* Sector Performance */}
          <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
            <div className="flex items-center justify-between border-b border-white/[0.06] px-5 py-3">
              <div className="flex items-center gap-2">
                <Grid3X3 className="h-4 w-4 text-purple-400" />
                <h3 className="text-sm font-semibold text-white">Sector Performance</h3>
              </div>
              <Link href="/heatmap" className="text-xs text-white/30 hover:text-white/60 transition-colors">
                Heatmap →
              </Link>
            </div>
            <div className="divide-y divide-white/[0.03]">
              {sectorPerf.map((sector) => (
                <div key={sector.name} className="flex items-center justify-between px-5 py-2.5">
                  <span className="text-sm text-white/60">{sector.name}</span>
                  <div className="flex items-center gap-2">
                    <div className="h-1 w-16 rounded-full bg-white/[0.05] overflow-hidden">
                      <div
                        className={`h-full rounded-full ${sector.change >= 0 ? "bg-emerald-500/50" : "bg-red-500/50"}`}
                        style={{ width: `${Math.min(Math.abs(sector.change) * 20, 100)}%` }}
                      />
                    </div>
                    <span className={`text-xs font-mono font-medium ${sector.change >= 0 ? "text-emerald-400" : "text-red-400"}`}>
                      {sector.change >= 0 ? "+" : ""}{sector.change}%
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* News */}
      <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] overflow-hidden">
        <div className="flex items-center justify-between border-b border-white/[0.06] px-5 py-3">
          <div className="flex items-center gap-2">
            <Newspaper className="h-4 w-4 text-amber-400" />
            <h3 className="text-sm font-semibold text-white">Latest Market News</h3>
          </div>
        </div>
        <div className="grid grid-cols-1 gap-0 divide-y divide-white/[0.03] md:grid-cols-2 md:divide-y-0">
          {news?.slice(0, 8).map((article: any, i: number) => (
            <a
              key={i}
              href={article.url}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-start gap-3 px-5 py-4 transition-colors hover:bg-white/[0.02] border-b border-white/[0.03] md:border-b-0 md:odd:border-r"
            >
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium leading-snug text-white/80 line-clamp-2">
                  {article.title}
                </p>
                <div className="mt-2 flex items-center gap-2 text-[11px] text-white/25">
                  <span className="text-white/40">{article.source}</span>
                  <span>·</span>
                  <span className="flex items-center gap-1">
                    <Clock className="h-3 w-3" />
                    {timeAgo(article.published_at)}
                  </span>
                </div>
              </div>
              <ExternalLink className="mt-0.5 h-3.5 w-3.5 shrink-0 text-white/10" />
            </a>
          )) || (
            <p className="text-sm text-white/20 col-span-2 text-center py-12">
              Loading news…
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
