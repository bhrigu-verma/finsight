"use client";

import { useState } from "react";
import {
  usePortfolios,
  usePortfolio,
  useCreatePortfolio,
  useDeletePortfolio,
  useAddHolding,
  useRemoveHolding,
  usePortfolioAnalytics,
  useImportCSV,
} from "@/hooks/use-portfolio";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { StatCard } from "@/components/market/stat-card";
import { PageSkeleton, TableSkeleton } from "@/components/shared/loading";
import {
  Plus,
  Trash2,
  Upload,
  Briefcase,
  TrendingUp,
  TrendingDown,
  IndianRupee,
  PieChart,
} from "lucide-react";
import {
  formatCurrency,
  formatPercent,
  formatIndianNumber,
  gainLossColor,
  cn,
} from "@/lib/utils";
import Link from "next/link";

export default function PortfolioPage() {
  const { data: portfolios, isLoading } = usePortfolios();
  const createPortfolio = useCreatePortfolio();
  const [newName, setNewName] = useState("");
  const [selectedId, setSelectedId] = useState<string | null>(null);

  if (isLoading) return <PageSkeleton />;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold">Portfolio</h1>
          <p className="text-sm text-muted-foreground">
            Track your investments and analyze performance
          </p>
        </div>
        <Dialog>
          <DialogTrigger asChild>
            <Button>
              <Plus className="mr-2 h-4 w-4" /> New Portfolio
            </Button>
          </DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Create Portfolio</DialogTitle>
            </DialogHeader>
            <div className="space-y-4 pt-4">
              <Input
                placeholder="Portfolio name"
                value={newName}
                onChange={(e) => setNewName(e.target.value)}
              />
              <Button
                className="w-full"
                onClick={() => {
                  if (newName.trim()) {
                    createPortfolio.mutate(newName);
                    setNewName("");
                  }
                }}
                disabled={createPortfolio.isPending}
              >
                Create
              </Button>
            </div>
          </DialogContent>
        </Dialog>
      </div>

      {!portfolios || portfolios.length === 0 ? (
        <div className="flex flex-col items-center justify-center rounded-lg border border-dashed border-border py-20">
          <Briefcase className="h-12 w-12 text-muted-foreground/50" />
          <p className="mt-4 text-muted-foreground">
            No portfolios yet. Create one to get started.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {portfolios.map((p: any) => (
            <Card
              key={p.id}
              className={cn(
                "cursor-pointer transition-all hover:border-blue-500/30",
                selectedId === p.id && "border-blue-500"
              )}
              onClick={() => setSelectedId(p.id)}
            >
              <CardContent className="p-4">
                <div className="flex items-center justify-between">
                  <h3 className="font-semibold">{p.name}</h3>
                  <Badge variant="secondary">
                    {p.holdings_count || 0} stocks
                  </Badge>
                </div>
                <div className="mt-3">
                  <p className="text-2xl font-bold">
                    {formatCurrency(p.total_value || 0)}
                  </p>
                  <p
                    className={cn(
                      "text-sm font-medium",
                      gainLossColor(p.total_pnl || 0)
                    )}
                  >
                    {formatCurrency(p.total_pnl || 0)} (
                    {formatPercent(p.total_pnl_percent || 0)})
                  </p>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      {/* Selected Portfolio Detail */}
      {selectedId && <PortfolioDetail portfolioId={selectedId} />}
    </div>
  );
}

function PortfolioDetail({ portfolioId }: { portfolioId: string }) {
  const { data: portfolio, isLoading } = usePortfolio(portfolioId);
  const { data: analytics } = usePortfolioAnalytics(portfolioId);
  const deletePortfolio = useDeletePortfolio();
  const addHolding = useAddHolding(portfolioId);
  const removeHolding = useRemoveHolding(portfolioId);
  const importCSV = useImportCSV(portfolioId);

  const [showAdd, setShowAdd] = useState(false);
  const [holdingForm, setHoldingForm] = useState({
    symbol: "",
    quantity: "",
    buy_price: "",
  });

  if (isLoading) return <TableSkeleton />;
  if (!portfolio) return null;

  const handleAddHolding = () => {
    if (holdingForm.symbol && holdingForm.quantity && holdingForm.buy_price) {
      addHolding.mutate({
        symbol: holdingForm.symbol.toUpperCase(),
        quantity: parseInt(holdingForm.quantity),
        buy_price: parseFloat(holdingForm.buy_price),
      });
      setHoldingForm({ symbol: "", quantity: "", buy_price: "" });
      setShowAdd(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-xl font-bold">{portfolio.name}</h2>
        <div className="flex gap-2">
          <label className="cursor-pointer">
            <Button variant="outline" size="sm" asChild>
              <span>
                <Upload className="mr-1.5 h-3.5 w-3.5" /> Import CSV
              </span>
            </Button>
            <input
              type="file"
              accept=".csv"
              className="hidden"
              onChange={(e) => {
                const file = e.target.files?.[0];
                if (file) importCSV.mutate(file);
              }}
            />
          </label>
          <Button variant="outline" size="sm" onClick={() => setShowAdd(true)}>
            <Plus className="mr-1.5 h-3.5 w-3.5" /> Add Stock
          </Button>
          <Button
            variant="outline"
            size="sm"
            className="text-red-400 hover:text-red-300"
            onClick={() => deletePortfolio.mutate(portfolioId)}
          >
            <Trash2 className="h-3.5 w-3.5" />
          </Button>
        </div>
      </div>

      {/* Analytics Summary */}
      {analytics && (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          <StatCard
            title="Total Value"
            value={formatCurrency(analytics.total_value || 0)}
            icon={IndianRupee}
          />
          <StatCard
            title="Total P&L"
            value={formatCurrency(analytics.total_pnl || 0)}
            subtitle={formatPercent(analytics.total_pnl_percent || 0)}
            icon={analytics.total_pnl >= 0 ? TrendingUp : TrendingDown}
            trend={analytics.total_pnl >= 0 ? "up" : "down"}
          />
          <StatCard
            title="Day P&L"
            value={formatCurrency(analytics.day_pnl || 0)}
            icon={analytics.day_pnl >= 0 ? TrendingUp : TrendingDown}
            trend={analytics.day_pnl >= 0 ? "up" : "down"}
          />
          <StatCard title="Holdings" value={String(analytics.holdings_count || 0)} icon={PieChart} />
        </div>
      )}

      {/* Add Holding Dialog */}
      {showAdd && (
        <Card>
          <CardContent className="p-4">
            <div className="grid grid-cols-3 gap-3">
              <Input
                placeholder="Symbol (e.g. TCS)"
                value={holdingForm.symbol}
                onChange={(e) =>
                  setHoldingForm({ ...holdingForm, symbol: e.target.value })
                }
              />
              <Input
                type="number"
                placeholder="Quantity"
                value={holdingForm.quantity}
                onChange={(e) =>
                  setHoldingForm({ ...holdingForm, quantity: e.target.value })
                }
              />
              <Input
                type="number"
                placeholder="Avg Buy Price"
                value={holdingForm.buy_price}
                onChange={(e) =>
                  setHoldingForm({ ...holdingForm, buy_price: e.target.value })
                }
              />
            </div>
            <div className="mt-3 flex justify-end gap-2">
              <Button variant="ghost" size="sm" onClick={() => setShowAdd(false)}>
                Cancel
              </Button>
              <Button size="sm" onClick={handleAddHolding}>
                Add
              </Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Holdings Table */}
      <Card>
        <CardContent className="p-4">
          {portfolio.holdings?.length > 0 ? (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs text-muted-foreground">
                    <th className="pb-3 pr-4">Stock</th>
                    <th className="pb-3 pr-4 text-right">Qty</th>
                    <th className="pb-3 pr-4 text-right">Avg Price</th>
                    <th className="pb-3 pr-4 text-right">CMP</th>
                    <th className="pb-3 pr-4 text-right">P&L</th>
                    <th className="pb-3 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {portfolio.holdings.map((h: any) => {
                    const pnl =
                      (h.current_price - h.average_price) * h.quantity;
                    const pnlPercent =
                      ((h.current_price - h.average_price) / h.average_price) *
                      100;

                    return (
                      <tr
                        key={h.id}
                        className="border-b border-border/50 transition-colors hover:bg-accent/50"
                      >
                        <td className="py-3 pr-4">
                          <Link
                            href={`/company/${h.symbol}`}
                            className="font-medium hover:underline"
                          >
                            {h.symbol}
                          </Link>
                        </td>
                        <td className="py-3 pr-4 text-right font-mono">
                          {h.quantity}
                        </td>
                        <td className="py-3 pr-4 text-right font-mono">
                          {formatCurrency(h.average_price)}
                        </td>
                        <td className="py-3 pr-4 text-right font-mono">
                          {formatCurrency(h.current_price || 0)}
                        </td>
                        <td
                          className={cn(
                            "py-3 pr-4 text-right font-mono",
                            gainLossColor(pnl)
                          )}
                        >
                          {formatCurrency(pnl)} ({formatPercent(pnlPercent)})
                        </td>
                        <td className="py-3 text-right">
                          <Button
                            variant="ghost"
                            size="icon"
                            className="h-7 w-7 text-red-400 hover:text-red-300"
                            onClick={() => removeHolding.mutate(h.id)}
                          >
                            <Trash2 className="h-3.5 w-3.5" />
                          </Button>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          ) : (
            <p className="py-8 text-center text-sm text-muted-foreground">
              No holdings. Add stocks or import from Zerodha/Groww CSV.
            </p>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
