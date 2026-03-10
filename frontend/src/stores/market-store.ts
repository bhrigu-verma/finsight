import { create } from "zustand";

interface MarketState {
  watchlist: string[];
  addToWatchlist: (symbol: string) => void;
  removeFromWatchlist: (symbol: string) => void;
  toggleWatchlist: (symbol: string) => void;

  selectedIndex: string;
  setSelectedIndex: (index: string) => void;
}

const getStoredWatchlist = (): string[] => {
  if (typeof window === "undefined") return [];
  try {
    return JSON.parse(localStorage.getItem("finsight_watchlist") || "[]");
  } catch {
    return [];
  }
};

export const useMarketStore = create<MarketState>((set, get) => ({
  watchlist: getStoredWatchlist(),

  addToWatchlist: (symbol) => {
    const next = [...new Set([...get().watchlist, symbol])];
    localStorage.setItem("finsight_watchlist", JSON.stringify(next));
    set({ watchlist: next });
  },

  removeFromWatchlist: (symbol) => {
    const next = get().watchlist.filter((s) => s !== symbol);
    localStorage.setItem("finsight_watchlist", JSON.stringify(next));
    set({ watchlist: next });
  },

  toggleWatchlist: (symbol) => {
    if (get().watchlist.includes(symbol)) {
      get().removeFromWatchlist(symbol);
    } else {
      get().addToWatchlist(symbol);
    }
  },

  selectedIndex: "NIFTY 50",
  setSelectedIndex: (index) => set({ selectedIndex: index }),
}));
