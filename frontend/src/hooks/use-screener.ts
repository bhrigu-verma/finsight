import { useQuery, useMutation } from "@tanstack/react-query";
import { screenerApi } from "@/lib/api";

export function useScreenerPresets() {
  return useQuery({
    queryKey: ["screener", "presets"],
    queryFn: () => screenerApi.presets().then((r) => r.data),
    staleTime: Infinity,
  });
}

export function useScreenerPreset(name: string) {
  return useQuery({
    queryKey: ["screener", "preset", name],
    queryFn: () => screenerApi.preset(name).then((r) => r.data),
    enabled: !!name,
  });
}

export function useScreenerMutation() {
  return useMutation({
    mutationFn: (filters: Record<string, unknown>) =>
      screenerApi.screen(filters).then((r) => r.data),
  });
}

export function useNLScreener() {
  return useMutation({
    mutationFn: (query: string) =>
      screenerApi.nlScreen(query).then((r) => r.data),
  });
}
