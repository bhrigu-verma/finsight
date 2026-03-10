import { useQuery } from "@tanstack/react-query";
import { marketApi } from "@/lib/api";

export function useMarketOverview() {
  return useQuery({
    queryKey: ["market", "overview"],
    queryFn: () => marketApi.overview().then((r) => r.data),
    refetchInterval: 60_000, // Refresh every minute
  });
}

export function useStockQuote(symbol: string) {
  return useQuery({
    queryKey: ["market", "quote", symbol],
    queryFn: () => marketApi.quote(symbol).then((r) => r.data),
    enabled: !!symbol,
    refetchInterval: 30_000,
  });
}

export function useIndexData(name: string) {
  return useQuery({
    queryKey: ["market", "index", name],
    queryFn: () => marketApi.index(name).then((r) => r.data),
    enabled: !!name,
    refetchInterval: 60_000,
  });
}

export function useFiiDii() {
  return useQuery({
    queryKey: ["market", "fii-dii"],
    queryFn: () => marketApi.fiiDii().then((r) => r.data),
    staleTime: 5 * 60_000,
  });
}

export function useMarketMovers(type: string = "gainers") {
  return useQuery({
    queryKey: ["market", "movers", type],
    queryFn: () => marketApi.movers(type).then((r) => r.data),
    refetchInterval: 60_000,
  });
}

export function usePriceHistory(symbol: string, period: string = "1M") {
  return useQuery({
    queryKey: ["market", "history", symbol, period],
    queryFn: () => marketApi.history(symbol, period).then((r) => r.data),
    enabled: !!symbol,
    staleTime: 5 * 60_000,
  });
}
