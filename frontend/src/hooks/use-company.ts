import { useQuery } from "@tanstack/react-query";
import { companyApi } from "@/lib/api";

export function useCompanyDetail(symbol: string) {
  return useQuery({
    queryKey: ["company", symbol],
    queryFn: () => companyApi.detail(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}

export function useCompanySearch(q: string) {
  return useQuery({
    queryKey: ["company", "search", q],
    queryFn: () => companyApi.search(q).then((r) => r.data),
    enabled: q.length >= 2,
    staleTime: 60_000,
  });
}

export function useFinancials(symbol: string, type: string = "quarterly") {
  return useQuery({
    queryKey: ["company", symbol, "financials", type],
    queryFn: () => companyApi.financials(symbol, type).then((r) => r.data),
    enabled: !!symbol,
  });
}

export function useShareholding(symbol: string) {
  return useQuery({
    queryKey: ["company", symbol, "shareholding"],
    queryFn: () => companyApi.shareholding(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}

export function useRedFlags(symbol: string) {
  return useQuery({
    queryKey: ["company", symbol, "red-flags"],
    queryFn: () => companyApi.redFlags(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}

export function usePeerComparison(symbol: string) {
  return useQuery({
    queryKey: ["company", symbol, "peers"],
    queryFn: () => companyApi.peers(symbol).then((r) => r.data),
    enabled: !!symbol,
  });
}
