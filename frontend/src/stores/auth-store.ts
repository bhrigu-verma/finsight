import { create } from "zustand";
import { authApi } from "@/lib/api";

export interface User {
  id: string;
  name: string;
  email: string;
  subscription_tier: "free" | "pro" | "premium";
  created_at: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isLoading: boolean;
  isAuthenticated: boolean;

  login: (email: string, password: string) => Promise<void>;
  signup: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
  fetchUser: () => Promise<void>;
  setToken: (token: string, refreshToken: string) => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  token: typeof window !== "undefined" ? localStorage.getItem("finsight_token") : null,
  isLoading: false,
  isAuthenticated: false,

  setToken: (token: string, refreshToken: string) => {
    localStorage.setItem("finsight_token", token);
    localStorage.setItem("finsight_refresh_token", refreshToken);
    set({ token, isAuthenticated: true });
  },

  login: async (email: string, password: string) => {
    set({ isLoading: true });
    try {
      const { data } = await authApi.login(email, password);
      get().setToken(data.access_token, data.refresh_token);
      await get().fetchUser();
    } finally {
      set({ isLoading: false });
    }
  },

  signup: async (name: string, email: string, password: string) => {
    set({ isLoading: true });
    try {
      const { data } = await authApi.signup({ name, email, password });
      get().setToken(data.access_token, data.refresh_token);
      await get().fetchUser();
    } finally {
      set({ isLoading: false });
    }
  },

  logout: () => {
    localStorage.removeItem("finsight_token");
    localStorage.removeItem("finsight_refresh_token");
    set({ user: null, token: null, isAuthenticated: false });
  },

  fetchUser: async () => {
    try {
      const { data } = await authApi.me();
      set({ user: data, isAuthenticated: true });
    } catch {
      set({ user: null, isAuthenticated: false });
    }
  },
}));
