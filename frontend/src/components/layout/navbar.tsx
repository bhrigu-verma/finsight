"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState, useRef, useEffect } from "react";
import {
  Search,
  Bell,
  Menu,
  X,
  TrendingUp,
  User,
  LogOut,
  LayoutDashboard,
  SlidersHorizontal,
  Briefcase,
  FileText,
  Eye,
  Rocket,
  Grid3X3,
  Users,
  Layers,
  Layers2,
  BellRing,
  ChevronDown,
} from "lucide-react";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { useAuthStore } from "@/stores/auth-store";
import { useCompanySearch } from "@/hooks/use-company";

const primaryNav = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/screener", label: "Screener", icon: SlidersHorizontal },
  { href: "/portfolio", label: "Portfolio", icon: Briefcase },
  { href: "/research", label: "Research", icon: FileText },
];

const moreNav = [
  { href: "/watchlist", label: "Watchlist", icon: Eye },
  { href: "/heatmap", label: "Heatmap", icon: Grid3X3 },
  { href: "/options", label: "Options Chain", icon: Layers },
  { href: "/ipo", label: "IPO Tracker", icon: Rocket },
  { href: "/insider-trades", label: "Insider Trades", icon: Users },
  { href: "/mf-overlap", label: "MF Overlap", icon: Layers2 },
  { href: "/alerts", label: "Alerts", icon: BellRing },
];

export function Navbar() {
  const pathname = usePathname();
  const { isAuthenticated, user, logout } = useAuthStore();
  const [searchQuery, setSearchQuery] = useState("");
  const [showSearch, setShowSearch] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [moreOpen, setMoreOpen] = useState(false);
  const moreRef = useRef<HTMLDivElement>(null);

  const { data: searchResults } = useCompanySearch(searchQuery);

  const isMoreActive = moreNav.some((link) => pathname === link.href);

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (moreRef.current && !moreRef.current.contains(event.target as Node)) {
        setMoreOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <nav className="sticky top-0 z-50 border-b border-white/[0.06] bg-[#060611]/80 backdrop-blur-xl">
      <div className="mx-auto flex h-14 max-w-[1400px] items-center justify-between px-4">
        {/* Logo */}
        <Link href={isAuthenticated ? "/dashboard" : "/"} className="flex items-center gap-2.5">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-violet-500">
            <TrendingUp className="h-4 w-4 text-white" />
          </div>
          <span className="text-lg font-bold text-white">FinSight</span>
        </Link>

        {/* Desktop Nav */}
        <div className="hidden items-center gap-0.5 lg:flex">
          {primaryNav.map((link) => {
            const Icon = link.icon;
            return (
              <Link
                key={link.href}
                href={link.href}
                className={cn(
                  "flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition-all",
                  pathname === link.href
                    ? "bg-white/[0.08] text-white"
                    : "text-white/40 hover:bg-white/[0.04] hover:text-white/70"
                )}
              >
                <Icon className="h-3.5 w-3.5" />
                {link.label}
              </Link>
            );
          })}

          {/* More Dropdown */}
          <div className="relative" ref={moreRef}>
            <button
              onClick={() => setMoreOpen(!moreOpen)}
              className={cn(
                "flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition-all",
                isMoreActive || moreOpen
                  ? "bg-white/[0.08] text-white"
                  : "text-white/40 hover:bg-white/[0.04] hover:text-white/70"
              )}
            >
              More
              <ChevronDown className={cn("h-3 w-3 transition-transform", moreOpen && "rotate-180")} />
            </button>
            {moreOpen && (
              <div className="absolute left-0 top-full mt-2 w-52 rounded-xl border border-white/[0.08] bg-[#0c0c1d]/95 backdrop-blur-xl p-1.5 shadow-2xl shadow-black/50">
                {moreNav.map((link) => {
                  const Icon = link.icon;
                  return (
                    <Link
                      key={link.href}
                      href={link.href}
                      onClick={() => setMoreOpen(false)}
                      className={cn(
                        "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm transition-all",
                        pathname === link.href
                          ? "bg-white/[0.08] text-white"
                          : "text-white/40 hover:bg-white/[0.04] hover:text-white/70"
                      )}
                    >
                      <Icon className="h-3.5 w-3.5" />
                      {link.label}
                    </Link>
                  );
                })}
              </div>
            )}
          </div>
        </div>

        {/* Right section */}
        <div className="flex items-center gap-2">
          {/* Search */}
          <div className="relative hidden md:block">
            <Search className="absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-white/20" />
            <input
              placeholder="Search stocks…"
              className="w-56 rounded-lg border border-white/[0.06] bg-white/[0.02] py-1.5 pl-9 pr-3 text-sm text-white placeholder:text-white/20 outline-none focus:border-blue-500/30 transition-colors"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onFocus={() => setShowSearch(true)}
              onBlur={() => setTimeout(() => setShowSearch(false), 200)}
            />
            {showSearch && searchResults && searchResults.length > 0 && (
              <div className="absolute top-full mt-2 w-full rounded-xl border border-white/[0.08] bg-[#0c0c1d]/95 backdrop-blur-xl shadow-2xl shadow-black/50 overflow-hidden">
                {searchResults.slice(0, 6).map((company: any) => (
                  <Link
                    key={company.symbol}
                    href={`/company/${company.symbol}`}
                    className="flex items-center justify-between px-3 py-2.5 text-sm hover:bg-white/[0.04] transition-colors"
                  >
                    <span className="font-mono font-medium text-white">{company.symbol}</span>
                    <span className="text-white/30 truncate ml-2 text-xs">
                      {company.name}
                    </span>
                  </Link>
                ))}
              </div>
            )}
          </div>

          {isAuthenticated ? (
            <>
              <Link href="/alerts">
                <button className="relative rounded-lg p-2 text-white/30 hover:bg-white/[0.04] hover:text-white/60 transition-colors">
                  <Bell className="h-4 w-4" />
                  <span className="absolute top-1 right-1 h-1.5 w-1.5 rounded-full bg-amber-400" />
                </button>
              </Link>
              <div className="relative group">
                <button className="flex h-8 w-8 items-center justify-center rounded-lg bg-white/[0.04] text-white/40 hover:bg-white/[0.08] hover:text-white/60 transition-colors">
                  <User className="h-4 w-4" />
                </button>
                <div className="absolute right-0 top-full mt-2 hidden w-52 rounded-xl border border-white/[0.08] bg-[#0c0c1d]/95 backdrop-blur-xl p-1.5 shadow-2xl shadow-black/50 group-hover:block">
                  <div className="px-3 py-2">
                    <p className="text-sm font-medium text-white">{user?.name}</p>
                    <p className="text-xs text-white/30">{user?.subscription_tier}</p>
                  </div>
                  <hr className="my-1 border-white/[0.06]" />
                  <button
                    onClick={logout}
                    className="flex w-full items-center gap-2 rounded-lg px-3 py-2 text-sm text-red-400 hover:bg-red-500/10 transition-colors"
                  >
                    <LogOut className="h-3.5 w-3.5" /> Logout
                  </button>
                </div>
              </div>
            </>
          ) : (
            <div className="hidden gap-2 md:flex">
              <Link href="/auth/login">
                <button className="rounded-lg px-3 py-1.5 text-sm font-medium text-white/40 hover:text-white/70 transition-colors">
                  Log in
                </button>
              </Link>
              <Link href="/auth/signup">
                <button className="rounded-lg bg-gradient-to-r from-blue-500 to-violet-500 px-4 py-1.5 text-sm font-medium text-white transition-all hover:shadow-lg hover:shadow-blue-500/25">
                  Sign up
                </button>
              </Link>
            </div>
          )}

          {/* Mobile menu toggle */}
          <button
            className="rounded-lg p-2 text-white/40 hover:bg-white/[0.04] lg:hidden"
            onClick={() => setMobileOpen(!mobileOpen)}
          >
            {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </div>

      {/* Mobile menu */}
      {mobileOpen && (
        <div className="border-t border-white/[0.06] px-4 pb-4 lg:hidden bg-[#060611]/95 backdrop-blur-xl">
          <div className="py-2 text-[10px] font-semibold uppercase tracking-wider text-white/20">
            Main
          </div>
          {primaryNav.map((link) => {
            const Icon = link.icon;
            return (
              <Link
                key={link.href}
                href={link.href}
                onClick={() => setMobileOpen(false)}
                className={cn(
                  "flex items-center gap-2.5 rounded-lg px-3 py-2.5 text-sm font-medium",
                  pathname === link.href
                    ? "bg-white/[0.08] text-white"
                    : "text-white/40"
                )}
              >
                <Icon className="h-4 w-4" />
                {link.label}
              </Link>
            );
          })}
          <div className="mt-2 py-2 text-[10px] font-semibold uppercase tracking-wider text-white/20">
            Tools
          </div>
          {moreNav.map((link) => {
            const Icon = link.icon;
            return (
              <Link
                key={link.href}
                href={link.href}
                onClick={() => setMobileOpen(false)}
                className={cn(
                  "flex items-center gap-2.5 rounded-lg px-3 py-2.5 text-sm font-medium",
                  pathname === link.href
                    ? "bg-white/[0.08] text-white"
                    : "text-white/40"
                )}
              >
                <Icon className="h-4 w-4" />
                {link.label}
              </Link>
            );
          })}
          {!isAuthenticated && (
            <div className="mt-3 flex gap-2 border-t border-white/[0.06] pt-3">
              <Link href="/auth/login" className="flex-1" onClick={() => setMobileOpen(false)}>
                <button className="w-full rounded-lg border border-white/[0.06] py-2 text-sm font-medium text-white/60">
                  Log in
                </button>
              </Link>
              <Link href="/auth/signup" className="flex-1" onClick={() => setMobileOpen(false)}>
                <button className="w-full rounded-lg bg-gradient-to-r from-blue-500 to-violet-500 py-2 text-sm font-medium text-white">
                  Sign up
                </button>
              </Link>
            </div>
          )}
        </div>
      )}
    </nav>
  );
}
