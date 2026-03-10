import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { portfolioApi } from "@/lib/api";
import toast from "react-hot-toast";

export function usePortfolios() {
  return useQuery({
    queryKey: ["portfolios"],
    queryFn: () => portfolioApi.list().then((r) => r.data),
  });
}

export function usePortfolio(id: string) {
  return useQuery({
    queryKey: ["portfolio", id],
    queryFn: () => portfolioApi.get(id).then((r) => r.data),
    enabled: !!id,
  });
}

export function usePortfolioAnalytics(id: string) {
  return useQuery({
    queryKey: ["portfolio", id, "analytics"],
    queryFn: () => portfolioApi.analytics(id).then((r) => r.data),
    enabled: !!id,
  });
}

export function useCreatePortfolio() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (name: string) => portfolioApi.create(name).then((r) => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["portfolios"] });
      toast.success("Portfolio created");
    },
    onError: () => toast.error("Failed to create portfolio"),
  });
}

export function useDeletePortfolio() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: string) => portfolioApi.delete(id),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["portfolios"] });
      toast.success("Portfolio deleted");
    },
  });
}

export function useAddHolding(portfolioId: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: Record<string, unknown>) =>
      portfolioApi.addHolding(portfolioId, data).then((r) => r.data),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["portfolio", portfolioId] });
      toast.success("Holding added");
    },
    onError: () => toast.error("Failed to add holding"),
  });
}

export function useRemoveHolding(portfolioId: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (holdingId: string) =>
      portfolioApi.removeHolding(portfolioId, holdingId),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["portfolio", portfolioId] });
      toast.success("Holding removed");
    },
  });
}

export function useImportCSV(portfolioId: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (file: File) => portfolioApi.importCsv(portfolioId, file),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["portfolio", portfolioId] });
      toast.success("CSV imported successfully");
    },
    onError: () => toast.error("Failed to import CSV"),
  });
}
