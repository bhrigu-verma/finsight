"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Calendar,
  TrendingUp,
  TrendingDown,
  Clock,
  CheckCircle2,
  AlertCircle,
  ArrowUpRight,
  Filter,
  Search,
  IndianRupee,
  Users,
  BarChart3,
  Sparkles,
} from "lucide-react";
import { Navbar } from "@/components/layout/navbar";
import { GradientText } from "@/components/ui/gradient-text";

type IPOStatus = "upcoming" | "live" | "listed" | "closed";

interface IPO {
  name: string;
  symbol: string;
  priceRange: string;
  lotSize: number;
  issueSize: string;
  openDate: string;
  closeDate: string;
  listingDate: string;
  status: IPOStatus;
  gmp: number;
  subscriptionTimes?: number;
  listingPrice?: number;
  listingGain?: number;
  category: string;
  retailSubscription?: number;
  niiSubscription?: number;
  qibSubscription?: number;
}

const mockIPOs: IPO[] = [
  {
    name: "Aditya Birla Sun Life AMC",
    symbol: "ABSLAMC",
    priceRange: "₹695 - ₹712",
    lotSize: 20,
    issueSize: "₹2,768 Cr",
    openDate: "Feb 15, 2025",
    closeDate: "Feb 18, 2025",
    listingDate: "Feb 22, 2025",
    status: "upcoming",
    gmp: 85,
    category: "Mainboard",
  },
  {
    name: "Hexaware Technologies",
    symbol: "HEXAWARE",
    priceRange: "₹674 - ₹708",
    lotSize: 21,
    issueSize: "₹9,950 Cr",
    openDate: "Feb 12, 2025",
    closeDate: "Feb 14, 2025",
    listingDate: "Feb 19, 2025",
    status: "live",
    gmp: 42,
    subscriptionTimes: 8.4,
    category: "Mainboard",
    retailSubscription: 4.2,
    niiSubscription: 12.8,
    qibSubscription: 18.5,
  },
  {
    name: "Dr Agarwals Eye Hospital",
    symbol: "DRAGARWAL",
    priceRange: "₹382 - ₹402",
    lotSize: 37,
    issueSize: "₹3,027 Cr",
    openDate: "Feb 10, 2025",
    closeDate: "Feb 12, 2025",
    listingDate: "Feb 17, 2025",
    status: "live",
    gmp: 120,
    subscriptionTimes: 32.6,
    category: "Mainboard",
    retailSubscription: 15.4,
    niiSubscription: 45.2,
    qibSubscription: 62.8,
  },
  {
    name: "Quality Power Electrical",
    symbol: "QUALPOWER",
    priceRange: "₹401 - ₹425",
    lotSize: 35,
    issueSize: "₹858 Cr",
    openDate: "Feb 5, 2025",
    closeDate: "Feb 7, 2025",
    listingDate: "Feb 12, 2025",
    status: "listed",
    gmp: 0,
    subscriptionTimes: 186.5,
    listingPrice: 685.0,
    listingGain: 61.18,
    category: "Mainboard",
    retailSubscription: 52.3,
    niiSubscription: 245.6,
    qibSubscription: 312.4,
  },
  {
    name: "Nuvoton Technology India",
    symbol: "NUVOTON",
    priceRange: "₹125 - ₹131",
    lotSize: 100,
    issueSize: "₹248 Cr",
    openDate: "Feb 3, 2025",
    closeDate: "Feb 5, 2025",
    listingDate: "Feb 10, 2025",
    status: "listed",
    gmp: 0,
    subscriptionTimes: 12.3,
    listingPrice: 142.0,
    listingGain: 8.40,
    category: "SME",
    retailSubscription: 8.2,
    niiSubscription: 18.4,
    qibSubscription: 22.1,
  },
  {
    name: "Vikran Engineering",
    symbol: "VIKRAN",
    priceRange: "₹52 - ₹55",
    lotSize: 2000,
    issueSize: "₹32 Cr",
    openDate: "Feb 1, 2025",
    closeDate: "Feb 4, 2025",
    listingDate: "Feb 7, 2025",
    status: "listed",
    gmp: 0,
    subscriptionTimes: 3.2,
    listingPrice: 48.0,
    listingGain: -12.73,
    category: "SME",
    retailSubscription: 2.1,
    niiSubscription: 4.5,
    qibSubscription: 6.2,
  },
];

const statusConfig = {
  upcoming: { label: "Upcoming", icon: Clock, color: "text-amber-400", bg: "bg-amber-500/10", border: "border-amber-500/20" },
  live: { label: "Live Now", icon: AlertCircle, color: "text-blue-400", bg: "bg-blue-500/10", border: "border-blue-500/20" },
  listed: { label: "Listed", icon: CheckCircle2, color: "text-emerald-400", bg: "bg-emerald-500/10", border: "border-emerald-500/20" },
  closed: { label: "Closed", icon: CheckCircle2, color: "text-white/30", bg: "bg-white/[0.03]", border: "border-white/[0.06]" },
};

const fadeUp = {
  hidden: { opacity: 0, y: 20 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.5 } },
};

export default function IPOTrackerPage() {
  const [activeTab, setActiveTab] = useState<IPOStatus | "all">("all");
  const [searchQuery, setSearchQuery] = useState("");

  const filteredIPOs = mockIPOs.filter((ipo) => {
    const matchesTab = activeTab === "all" || ipo.status === activeTab;
    const matchesSearch =
      ipo.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      ipo.symbol.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesTab && matchesSearch;
  });

  const liveCount = mockIPOs.filter((i) => i.status === "live").length;
  const upcomingCount = mockIPOs.filter((i) => i.status === "upcoming").length;
  const avgListingGain =
    mockIPOs
      .filter((i) => i.listingGain !== undefined)
      .reduce((sum, i) => sum + (i.listingGain || 0), 0) /
    mockIPOs.filter((i) => i.listingGain !== undefined).length;

  return (
    <div className="min-h-screen bg-[#060611]">
      <Navbar />
      <div className="mx-auto max-w-7xl px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <div className="mb-2 inline-flex items-center gap-2 rounded-full border border-pink-500/20 bg-pink-500/5 px-3 py-1 text-xs font-medium text-pink-400">
            <Sparkles className="h-3 w-3" />
            IPO COMMAND CENTER
          </div>
          <h1 className="text-3xl font-bold text-white">
            IPO Tracker
          </h1>
          <p className="mt-1 text-sm text-white/40">
            Track upcoming, live, and recently listed IPOs with GMP estimates
          </p>
        </div>

        {/* Stats Cards */}
        <div className="mb-8 grid grid-cols-2 gap-4 md:grid-cols-4">
          {[
            { label: "Live IPOs", value: liveCount.toString(), icon: AlertCircle, color: "text-blue-400", iconBg: "bg-blue-500/10" },
            { label: "Upcoming", value: upcomingCount.toString(), icon: Clock, color: "text-amber-400", iconBg: "bg-amber-500/10" },
            { label: "Avg Listing Gain", value: `${avgListingGain.toFixed(1)}%`, icon: TrendingUp, color: avgListingGain >= 0 ? "text-emerald-400" : "text-red-400", iconBg: avgListingGain >= 0 ? "bg-emerald-500/10" : "bg-red-500/10" },
            { label: "Total Listed (2025)", value: "24", icon: BarChart3, color: "text-purple-400", iconBg: "bg-purple-500/10" },
          ].map((stat, i) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.1 }}
              className="rounded-2xl border border-white/[0.06] bg-white/[0.02] p-5"
            >
              <div className="flex items-center justify-between">
                <span className="text-xs text-white/40">{stat.label}</span>
                <div className={`rounded-lg ${stat.iconBg} p-2`}>
                  <stat.icon className={`h-4 w-4 ${stat.color}`} />
                </div>
              </div>
              <div className={`mt-2 text-2xl font-bold ${stat.color}`}>{stat.value}</div>
            </motion.div>
          ))}
        </div>

        {/* Filter Tabs & Search */}
        <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex gap-2">
            {(["all", "live", "upcoming", "listed"] as const).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`rounded-xl px-4 py-2 text-xs font-medium transition-all ${
                  activeTab === tab
                    ? "bg-blue-500/10 text-blue-400 border border-blue-500/20"
                    : "text-white/40 hover:text-white/60 border border-transparent"
                }`}
              >
                {tab === "all" ? "All IPOs" : tab.charAt(0).toUpperCase() + tab.slice(1)}
                {tab === "live" && liveCount > 0 && (
                  <span className="ml-1.5 inline-flex h-4 w-4 items-center justify-center rounded-full bg-blue-500 text-[10px] text-white">
                    {liveCount}
                  </span>
                )}
              </button>
            ))}
          </div>
          <div className="relative">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/30" />
            <input
              type="text"
              placeholder="Search IPOs..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="rounded-xl border border-white/[0.06] bg-white/[0.02] py-2 pl-10 pr-4 text-sm text-white placeholder:text-white/30 outline-none focus:border-blue-500/30 w-64"
            />
          </div>
        </div>

        {/* IPO Cards */}
        <div className="space-y-4">
          {filteredIPOs.map((ipo, i) => {
            const cfg = statusConfig[ipo.status];
            return (
              <motion.div
                key={ipo.symbol}
                variants={fadeUp}
                initial="hidden"
                animate="visible"
                transition={{ delay: i * 0.08 }}
                className={`rounded-2xl border ${cfg.border} bg-white/[0.02] p-6 transition-colors hover:bg-white/[0.03]`}
              >
                <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
                  {/* Left: IPO Info */}
                  <div className="flex-1">
                    <div className="flex items-center gap-3">
                      <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-blue-500/20 to-purple-500/20 text-xs font-bold text-blue-400">
                        {ipo.symbol.slice(0, 2)}
                      </div>
                      <div>
                        <div className="flex items-center gap-2">
                          <h3 className="font-semibold text-white">{ipo.name}</h3>
                          <span className={`inline-flex items-center gap-1 rounded-full ${cfg.bg} px-2 py-0.5 text-[10px] font-medium ${cfg.color}`}>
                            <cfg.icon className="h-3 w-3" />
                            {cfg.label}
                          </span>
                          <span className="rounded-full bg-white/[0.04] px-2 py-0.5 text-[10px] text-white/30">
                            {ipo.category}
                          </span>
                        </div>
                        <div className="mt-0.5 flex items-center gap-4 text-xs text-white/40">
                          <span>Price: {ipo.priceRange}</span>
                          <span>Lot Size: {ipo.lotSize}</span>
                          <span>Issue: {ipo.issueSize}</span>
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Center: Dates */}
                  <div className="flex gap-6 text-xs">
                    <div>
                      <div className="text-white/30">Open</div>
                      <div className="font-medium text-white/70">{ipo.openDate}</div>
                    </div>
                    <div>
                      <div className="text-white/30">Close</div>
                      <div className="font-medium text-white/70">{ipo.closeDate}</div>
                    </div>
                    <div>
                      <div className="text-white/30">Listing</div>
                      <div className="font-medium text-white/70">{ipo.listingDate}</div>
                    </div>
                  </div>

                  {/* Right: GMP / Listing Gain */}
                  <div className="flex items-center gap-4">
                    {ipo.status !== "listed" ? (
                      <div className="text-right">
                        <div className="text-xs text-white/30">Est. GMP</div>
                        <div className={`text-lg font-bold ${ipo.gmp > 0 ? "text-emerald-400" : "text-white/50"}`}>
                          {ipo.gmp > 0 ? `+₹${ipo.gmp}` : "—"}
                        </div>
                      </div>
                    ) : (
                      <div className="text-right">
                        <div className="text-xs text-white/30">Listing Gain</div>
                        <div className={`text-lg font-bold ${(ipo.listingGain || 0) >= 0 ? "text-emerald-400" : "text-red-400"}`}>
                          {(ipo.listingGain || 0) >= 0 ? "+" : ""}{ipo.listingGain?.toFixed(1)}%
                        </div>
                        <div className="text-xs text-white/30">@ ₹{ipo.listingPrice}</div>
                      </div>
                    )}
                  </div>
                </div>

                {/* Subscription Details (for live & listed) */}
                {ipo.subscriptionTimes && (
                  <div className="mt-4 grid grid-cols-4 gap-4 border-t border-white/[0.04] pt-4">
                    <div>
                      <div className="text-xs text-white/30">Total Subscription</div>
                      <div className="text-sm font-bold text-white">{ipo.subscriptionTimes}x</div>
                    </div>
                    <div>
                      <div className="text-xs text-white/30">Retail</div>
                      <div className="text-sm font-medium text-blue-400">{ipo.retailSubscription}x</div>
                    </div>
                    <div>
                      <div className="text-xs text-white/30">NII/HNI</div>
                      <div className="text-sm font-medium text-purple-400">{ipo.niiSubscription}x</div>
                    </div>
                    <div>
                      <div className="text-xs text-white/30">QIB</div>
                      <div className="text-sm font-medium text-emerald-400">{ipo.qibSubscription}x</div>
                    </div>
                  </div>
                )}
              </motion.div>
            );
          })}

          {filteredIPOs.length === 0 && (
            <div className="rounded-2xl border border-white/[0.06] bg-white/[0.02] py-16 text-center">
              <div className="text-white/30">No IPOs found matching your criteria</div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
