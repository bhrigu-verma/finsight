"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useScreenerPresets, useScreenerPreset, useNLScreener, useScreenerMutation } from "@/hooks/use-screener";
import { formatCurrency, formatPercent, gainLossColor, formatMarketCap, cn } from "@/lib/utils";
import { Search, Sparkles, Filter, SlidersHorizontal } from "lucide-react";
import Link from "next/link";
import { TableSkeleton } from "@/components/shared/loading";

export default function ScreenerPage() {
  const [nlQuery, setNlQuery] = useState("");
  const [activePreset, setActivePreset] = useState("");
  const [customFilters, setCustomFilters] = useState<Record<string, string>>({});
  const { data: presets } = useScreenerPresets();
  const { data: presetResults, isLoading: presetLoading } = useScreenerPreset(activePreset);
  const nlMutation = useNLScreener();
  const screenMutation = useScreenerMutation();

  const results = activePreset
    ? presetResults?.results
    : nlMutation.data?.results || screenMutation.data?.results;
  const isLoading = presetLoading || nlMutation.isPending || screenMutation.isPending;

  const handleNLSearch = () => {
    if (!nlQuery.trim()) return;
    setActivePreset("");
    nlMutation.mutate(nlQuery);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Stock Screener</h1>
        <p className="text-sm text-muted-foreground">
          Find stocks using presets or natural language queries
        </p>
      </div>

      {/* NL Search */}
      <Card>
        <CardContent className="p-4">
          <div className="flex gap-2">
            <div className="relative flex-1">
              <Sparkles className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-blue-500" />
              <Input
                placeholder='Try "large cap IT stocks with PE under 25" or "high dividend yield banks"…'
                value={nlQuery}
                onChange={(e) => setNlQuery(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && handleNLSearch()}
                className="pl-10"
              />
            </div>
            <Button onClick={handleNLSearch} disabled={nlMutation.isPending}>
              <Search className="mr-2 h-4 w-4" />
              Search
            </Button>
          </div>
          {nlMutation.data?.parsed_filters && (
            <div className="mt-3 flex flex-wrap gap-1">
              <span className="text-xs text-muted-foreground">Parsed:</span>
              {Object.entries(nlMutation.data.parsed_filters).map(([k, v]) => (
                <Badge key={k} variant="secondary" className="text-xs">
                  {k}: {String(v)}
                </Badge>
              ))}
            </div>
          )}
        </CardContent>
      </Card>

      <Tabs defaultValue="presets">
        <TabsList>
          <TabsTrigger value="presets">
            <SlidersHorizontal className="mr-1.5 h-3.5 w-3.5" />
            Presets
          </TabsTrigger>
          <TabsTrigger value="custom">
            <Filter className="mr-1.5 h-3.5 w-3.5" />
            Custom
          </TabsTrigger>
        </TabsList>

        <TabsContent value="presets" className="mt-4">
          <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
            {(presets || []).map((p: any) => (
              <button
                key={p.name}
                onClick={() => setActivePreset(p.name)}
                className={cn(
                  "rounded-lg border p-3 text-left transition-all hover:border-blue-500/50",
                  activePreset === p.name
                    ? "border-blue-500 bg-blue-500/5"
                    : "border-border"
                )}
              >
                <p className="text-sm font-medium">{p.label}</p>
                <p className="mt-1 text-xs text-muted-foreground line-clamp-2">
                  {p.description}
                </p>
              </button>
            ))}
          </div>
        </TabsContent>

        <TabsContent value="custom" className="mt-4">
          <Card>
            <CardContent className="p-4">
              <div className="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-4">
                {[
                  { label: "Min Market Cap (Cr)", key: "min_market_cap" },
                  { label: "Max PE Ratio", key: "max_pe" },
                  { label: "Min ROE %", key: "min_roe" },
                  { label: "Min Dividend Yield %", key: "min_dividend_yield" },
                  { label: "Max Debt/Equity", key: "max_debt_to_equity" },
                  { label: "Min Promoter %", key: "min_promoter_holding" },
                  { label: "Sector", key: "sector" },
                  { label: "Min Revenue Growth %", key: "min_revenue_growth" },
                ].map((filter) => (
                  <div key={filter.key}>
                    <label className="text-xs text-muted-foreground">
                      {filter.label}
                    </label>
                    <Input
                      className="mt-1"
                      placeholder="—"
                      value={customFilters[filter.key] || ""}
                      onChange={(e) => {
                        setCustomFilters((prev) => ({
                          ...prev,
                          [filter.key]: e.target.value,
                        }));
                      }}
                    />
                  </div>
                ))}
              </div>
              <Button
                className="mt-4"
                onClick={() => screenMutation.mutate({})}
              >
                Apply Filters
              </Button>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>

      {/* Results Table */}
      {isLoading ? (
        <TableSkeleton rows={8} />
      ) : results && results.length > 0 ? (
        <Card>
          <CardHeader>
            <CardTitle className="text-base">
              {results.length} stocks found
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs text-muted-foreground">
                    <th className="pb-3 pr-4">Stock</th>
                    <th className="pb-3 pr-4 text-right">Price</th>
                    <th className="pb-3 pr-4 text-right">Change</th>
                    <th className="pb-3 pr-4 text-right hidden sm:table-cell">Market Cap</th>
                    <th className="pb-3 pr-4 text-right hidden md:table-cell">PE</th>
                    <th className="pb-3 pr-4 text-right hidden lg:table-cell">ROE</th>
                    <th className="pb-3 text-right hidden lg:table-cell">Div Yield</th>
                  </tr>
                </thead>
                <tbody>
                  {results.map((stock: any) => (
                    <tr
                      key={stock.symbol}
                      className="border-b border-border/50 transition-colors hover:bg-accent/50"
                    >
                      <td className="py-3 pr-4">
                        <Link
                          href={`/company/${stock.symbol}`}
                          className="hover:underline"
                        >
                          <span className="font-medium">{stock.symbol}</span>
                          <br />
                          <span className="text-xs text-muted-foreground">
                            {stock.name}
                          </span>
                        </Link>
                      </td>
                      <td className="py-3 pr-4 text-right font-mono">
                        {formatCurrency(stock.price || 0)}
                      </td>
                      <td
                        className={cn(
                          "py-3 pr-4 text-right font-mono",
                          gainLossColor(stock.change_percent || 0)
                        )}
                      >
                        {formatPercent(stock.change_percent || 0)}
                      </td>
                      <td className="py-3 pr-4 text-right hidden sm:table-cell">
                        {stock.market_cap
                          ? formatMarketCap(stock.market_cap)
                          : "—"}
                      </td>
                      <td className="py-3 pr-4 text-right hidden md:table-cell font-mono">
                        {stock.pe_ratio?.toFixed(1) || "—"}
                      </td>
                      <td className="py-3 pr-4 text-right hidden lg:table-cell font-mono">
                        {stock.roe ? `${stock.roe.toFixed(1)}%` : "—"}
                      </td>
                      <td className="py-3 text-right hidden lg:table-cell font-mono">
                        {stock.dividend_yield
                          ? `${stock.dividend_yield.toFixed(2)}%`
                          : "—"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>
      ) : results ? (
        <div className="flex flex-col items-center justify-center rounded-lg border border-dashed border-border py-16">
          <Search className="h-10 w-10 text-muted-foreground/50" />
          <p className="mt-4 text-sm text-muted-foreground">
            No stocks match your criteria
          </p>
        </div>
      ) : null}
    </div>
  );
}
