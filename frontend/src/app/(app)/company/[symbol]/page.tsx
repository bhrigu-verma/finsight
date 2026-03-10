"use client";

import { useParams } from "next/navigation";
import { useCompanyDetail, useFinancials, useShareholding, useRedFlags, usePeerComparison } from "@/hooks/use-company";
import { usePriceHistory, useStockQuote } from "@/hooks/use-market";
import { useSentiment } from "@/hooks/use-research";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Button } from "@/components/ui/button";
import { PriceChart } from "@/components/charts/price-chart";
import { ShareholdingPieChart } from "@/components/charts/market-charts";
import { SentimentBadge } from "@/components/market/sentiment-badge";
import { StatCard } from "@/components/market/stat-card";
import { PageSkeleton, ChartSkeleton } from "@/components/shared/loading";
import { useMarketStore } from "@/stores/market-store";
import {
  formatCurrency,
  formatPercent,
  formatMarketCap,
  gainLossColor,
  formatIndianNumber,
  cn,
} from "@/lib/utils";
import {
  TrendingUp,
  TrendingDown,
  Star,
  StarOff,
  AlertTriangle,
  BarChart3,
  PieChart,
  FileText,
  Users,
} from "lucide-react";
import { useState } from "react";
import Link from "next/link";

export default function CompanyDetailPage() {
  const params = useParams();
  const symbol = params.symbol as string;
  const [period, setPeriod] = useState("1M");

  const { data: company, isLoading } = useCompanyDetail(symbol);
  const { data: quote } = useStockQuote(symbol);
  const { data: priceHistory } = usePriceHistory(symbol, period);
  const { data: financials } = useFinancials(symbol, "quarterly");
  const { data: shareholding } = useShareholding(symbol);
  const { data: redFlags } = useRedFlags(symbol);
  const { data: peers } = usePeerComparison(symbol);
  const { data: sentiment } = useSentiment(symbol);
  const { watchlist, toggleWatchlist } = useMarketStore();

  const isWatchlisted = watchlist.includes(symbol);

  if (isLoading) return <PageSkeleton />;
  if (!company) {
    return (
      <div className="flex h-96 items-center justify-center">
        <p className="text-muted-foreground">Company not found</p>
      </div>
    );
  }

  const price = quote?.last_price || company.last_price || 0;
  const change = quote?.change || company.change || 0;
  const changePercent = quote?.change_percent || company.change_percent || 0;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
        <div>
          <div className="flex items-center gap-3">
            <h1 className="text-2xl font-bold">{symbol}</h1>
            <Badge variant="outline">{company.exchange || "NSE"}</Badge>
            {sentiment && <SentimentBadge score={sentiment.score || 0} />}
          </div>
          <p className="mt-1 text-muted-foreground">{company.name}</p>
          <div className="mt-2 flex items-baseline gap-3">
            <span className="text-3xl font-bold">{formatCurrency(price)}</span>
            <span className={cn("text-lg font-semibold", gainLossColor(change))}>
              {change >= 0 ? "+" : ""}{change.toFixed(2)} ({formatPercent(changePercent)})
            </span>
          </div>
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => toggleWatchlist(symbol)}
          >
            {isWatchlisted ? (
              <><StarOff className="mr-1.5 h-4 w-4" /> Remove</>
            ) : (
              <><Star className="mr-1.5 h-4 w-4" /> Watch</>
            )}
          </Button>
        </div>
      </div>

      {/* Key Stats */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
        <StatCard title="Market Cap" value={formatMarketCap(company.market_cap || 0)} />
        <StatCard title="PE Ratio" value={company.pe_ratio?.toFixed(1) || "—"} />
        <StatCard title="ROE" value={company.roe ? `${company.roe.toFixed(1)}%` : "—"} />
        <StatCard title="Debt/Equity" value={company.debt_to_equity?.toFixed(2) || "—"} />
        <StatCard title="Div Yield" value={company.dividend_yield ? `${company.dividend_yield.toFixed(2)}%` : "—"} />
        <StatCard
          title="52W Range"
          value={company.week_52_high ? `${formatCurrency(company.week_52_low)} - ${formatCurrency(company.week_52_high)}` : "—"}
        />
      </div>

      {/* Chart */}
      <Card>
        <CardHeader className="flex flex-row items-center justify-between">
          <CardTitle>Price Chart</CardTitle>
          <div className="flex gap-1">
            {["1W", "1M", "3M", "6M", "1Y", "5Y"].map((p) => (
              <Button
                key={p}
                variant={period === p ? "default" : "ghost"}
                size="sm"
                className="h-7 px-2 text-xs"
                onClick={() => setPeriod(p)}
              >
                {p}
              </Button>
            ))}
          </div>
        </CardHeader>
        <CardContent>
          {priceHistory?.data ? (
            <PriceChart data={priceHistory.data} height={400} />
          ) : (
            <ChartSkeleton height={400} />
          )}
        </CardContent>
      </Card>

      <Tabs defaultValue="financials">
        <TabsList>
          <TabsTrigger value="financials">
            <BarChart3 className="mr-1.5 h-3.5 w-3.5" /> Financials
          </TabsTrigger>
          <TabsTrigger value="shareholding">
            <PieChart className="mr-1.5 h-3.5 w-3.5" /> Shareholding
          </TabsTrigger>
          <TabsTrigger value="peers">
            <Users className="mr-1.5 h-3.5 w-3.5" /> Peers
          </TabsTrigger>
          <TabsTrigger value="red-flags">
            <AlertTriangle className="mr-1.5 h-3.5 w-3.5" /> Red Flags
          </TabsTrigger>
        </TabsList>

        {/* Financials */}
        <TabsContent value="financials">
          <Card>
            <CardContent className="p-4">
              {financials?.length > 0 ? (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b border-border text-left text-xs text-muted-foreground">
                        <th className="pb-3 pr-4">Period</th>
                        <th className="pb-3 pr-4 text-right">Revenue</th>
                        <th className="pb-3 pr-4 text-right">Net Profit</th>
                        <th className="pb-3 pr-4 text-right">EPS</th>
                        <th className="pb-3 text-right">OPM %</th>
                      </tr>
                    </thead>
                    <tbody>
                      {financials.map((f: any, i: number) => (
                        <tr key={i} className="border-b border-border/50">
                          <td className="py-3 pr-4 font-medium">{f.period}</td>
                          <td className="py-3 pr-4 text-right font-mono">
                            {formatIndianNumber(f.revenue || 0)}
                          </td>
                          <td className={cn("py-3 pr-4 text-right font-mono", gainLossColor(f.net_profit || 0))}>
                            {formatIndianNumber(f.net_profit || 0)}
                          </td>
                          <td className="py-3 pr-4 text-right font-mono">
                            {f.eps?.toFixed(2) || "—"}
                          </td>
                          <td className="py-3 text-right font-mono">
                            {f.operating_margin ? `${f.operating_margin.toFixed(1)}%` : "—"}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ) : (
                <p className="py-8 text-center text-sm text-muted-foreground">
                  No financial data available
                </p>
              )}
            </CardContent>
          </Card>
        </TabsContent>

        {/* Shareholding */}
        <TabsContent value="shareholding">
          <Card>
            <CardContent className="p-4">
              {shareholding?.current ? (
                <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
                  <ShareholdingPieChart
                    data={[
                      { name: "Promoters", value: shareholding.current.promoters || 0 },
                      { name: "FII", value: shareholding.current.fii || 0 },
                      { name: "DII", value: shareholding.current.dii || 0 },
                      { name: "Public", value: shareholding.current.public || 0 },
                    ]}
                  />
                  <div className="space-y-3">
                    {[
                      { label: "Promoters", value: shareholding.current.promoters, pledged: shareholding.current.promoter_pledged },
                      { label: "FII", value: shareholding.current.fii },
                      { label: "DII", value: shareholding.current.dii },
                      { label: "Public", value: shareholding.current.public },
                    ].map((item) => (
                      <div key={item.label} className="flex items-center justify-between rounded-lg border border-border p-3">
                        <span className="text-sm">{item.label}</span>
                        <div className="text-right">
                          <span className="font-mono font-medium">{item.value?.toFixed(2)}%</span>
                          {item.pledged !== undefined && item.pledged > 0 && (
                            <p className="text-xs text-red-400">
                              {item.pledged.toFixed(1)}% pledged
                            </p>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              ) : (
                <p className="py-8 text-center text-sm text-muted-foreground">
                  No shareholding data available
                </p>
              )}
            </CardContent>
          </Card>
        </TabsContent>

        {/* Peers */}
        <TabsContent value="peers">
          <Card>
            <CardContent className="p-4">
              {peers?.length > 0 ? (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b border-border text-left text-xs text-muted-foreground">
                        <th className="pb-3 pr-4">Company</th>
                        <th className="pb-3 pr-4 text-right">Market Cap</th>
                        <th className="pb-3 pr-4 text-right">PE</th>
                        <th className="pb-3 pr-4 text-right">ROE</th>
                        <th className="pb-3 text-right">D/E</th>
                      </tr>
                    </thead>
                    <tbody>
                      {peers.map((peer: any) => (
                        <tr key={peer.symbol} className="border-b border-border/50">
                          <td className="py-3 pr-4">
                            <Link href={`/company/${peer.symbol}`} className="font-medium hover:underline">
                              {peer.symbol}
                            </Link>
                          </td>
                          <td className="py-3 pr-4 text-right">{formatMarketCap(peer.market_cap || 0)}</td>
                          <td className="py-3 pr-4 text-right font-mono">{peer.pe_ratio?.toFixed(1) || "—"}</td>
                          <td className="py-3 pr-4 text-right font-mono">{peer.roe ? `${peer.roe.toFixed(1)}%` : "—"}</td>
                          <td className="py-3 text-right font-mono">{peer.debt_to_equity?.toFixed(2) || "—"}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ) : (
                <p className="py-8 text-center text-sm text-muted-foreground">No peer data available</p>
              )}
            </CardContent>
          </Card>
        </TabsContent>

        {/* Red Flags */}
        <TabsContent value="red-flags">
          <Card>
            <CardContent className="p-4">
              {redFlags?.length > 0 ? (
                <div className="space-y-3">
                  {redFlags.map((flag: any, i: number) => (
                    <div
                      key={i}
                      className={cn(
                        "rounded-lg border p-4",
                        flag.severity === "high"
                          ? "border-red-500/30 bg-red-500/5"
                          : flag.severity === "medium"
                          ? "border-yellow-500/30 bg-yellow-500/5"
                          : "border-border"
                      )}
                    >
                      <div className="flex items-start gap-3">
                        <AlertTriangle
                          className={cn(
                            "mt-0.5 h-4 w-4",
                            flag.severity === "high" ? "text-red-500" : "text-yellow-500"
                          )}
                        />
                        <div>
                          <p className="font-medium text-sm">{flag.title}</p>
                          <p className="mt-1 text-xs text-muted-foreground">{flag.description}</p>
                          <Badge
                            variant={flag.severity === "high" ? "destructive" : "warning"}
                            className="mt-2"
                          >
                            {flag.severity}
                          </Badge>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="flex flex-col items-center py-8">
                  <Shield className="h-8 w-8 text-green-500" />
                  <p className="mt-2 text-sm text-muted-foreground">No red flags detected</p>
                </div>
              )}
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}

function Shield(props: any) {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}>
      <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
      <path d="m9 12 2 2 4-4" />
    </svg>
  );
}
