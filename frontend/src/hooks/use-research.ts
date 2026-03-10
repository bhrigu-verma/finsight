import { useQuery, useMutation } from "@tanstack/react-query";
import { researchApi } from "@/lib/api";

export function useSentiment(symbol: string) {
  return useQuery({
    queryKey: ["research", "sentiment", symbol],
    queryFn: () => researchApi.sentiment(symbol).then((r) => r.data),
    enabled: !!symbol,
    staleTime: 5 * 60_000,
  });
}

export function useNews(symbol?: string, limit: number = 20) {
  return useQuery({
    queryKey: ["research", "news", symbol, limit],
    queryFn: () => researchApi.news({ symbol, limit }).then((r) => r.data),
    refetchInterval: 5 * 60_000,
  });
}

export function useResearchReport(symbol: string) {
  return useQuery({
    queryKey: ["research", "report", symbol],
    queryFn: () => researchApi.getReport(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}

export function useGenerateReport() {
  return useMutation({
    mutationFn: (symbol: string) =>
      researchApi.report(symbol).then((r) => r.data),
  });
}

export function useResearchRedFlags(symbol: string) {
  return useQuery({
    queryKey: ["research", "red-flags", symbol],
    queryFn: () => researchApi.redFlags(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}
