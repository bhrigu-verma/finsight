import axios, { AxiosError, InternalAxiosRequestConfig } from "axios";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "/api/v1";

const api = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: { "Content-Type": "application/json" },
});

// Attach JWT token
api.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  if (typeof window !== "undefined") {
    const token = localStorage.getItem("finsight_token");
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

// Handle 401 — clear token & redirect
api.interceptors.response.use(
  (response) => response,
  (error: AxiosError) => {
    if (error.response?.status === 401 && typeof window !== "undefined") {
      localStorage.removeItem("finsight_token");
      localStorage.removeItem("finsight_refresh_token");
      // Only redirect if not already on auth page
      if (!window.location.pathname.startsWith("/auth")) {
        window.location.href = "/auth/login";
      }
    }
    return Promise.reject(error);
  }
);

export default api;

// ─── Auth ───────────────────────────────────────────────────

export const authApi = {
  login: (email: string, password: string) =>
    api.post("/auth/login", { email, password }),
  signup: (data: { name: string; email: string; password: string }) =>
    api.post("/auth/signup", data),
  refresh: (refresh_token: string) =>
    api.post("/auth/refresh", { refresh_token }),
  me: () => api.get("/auth/me"),
};

// ─── Market ─────────────────────────────────────────────────

export const marketApi = {
  overview: () => api.get("/market/overview"),
  quote: (symbol: string) => api.get(`/market/quote/${symbol}`),
  index: (name: string) => api.get(`/market/index/${name}`),
  fiiDii: () => api.get("/market/fii-dii"),
  movers: (type?: string) =>
    api.get("/market/movers", { params: { type } }),
  history: (symbol: string, period?: string) =>
    api.get(`/market/history/${symbol}`, { params: { period } }),
};

// ─── Company ────────────────────────────────────────────────

export const companyApi = {
  search: (q: string) => api.get("/company/search", { params: { q } }),
  detail: (symbol: string) => api.get(`/company/${symbol}`),
  financials: (symbol: string, type?: string) =>
    api.get(`/company/${symbol}/financials`, { params: { type } }),
  shareholding: (symbol: string) =>
    api.get(`/company/${symbol}/shareholding`),
  redFlags: (symbol: string) =>
    api.get(`/company/${symbol}/red-flags`),
  peers: (symbol: string) =>
    api.get(`/company/${symbol}/peers`),
};

// ─── Screener ───────────────────────────────────────────────

export const screenerApi = {
  screen: (filters: Record<string, unknown>) =>
    api.post("/screener/screen", filters),
  presets: () => api.get("/screener/presets"),
  preset: (name: string) => api.get(`/screener/preset/${name}`),
  nlScreen: (query: string) =>
    api.post("/screener/nl", { query }),
};

// ─── Portfolio ──────────────────────────────────────────────

export const portfolioApi = {
  list: () => api.get("/portfolio"),
  create: (name: string) => api.post("/portfolio", { name }),
  get: (id: string) => api.get(`/portfolio/${id}`),
  delete: (id: string) => api.delete(`/portfolio/${id}`),
  addHolding: (id: string, data: Record<string, unknown>) =>
    api.post(`/portfolio/${id}/holdings`, data),
  removeHolding: (portfolioId: string, holdingId: string) =>
    api.delete(`/portfolio/${portfolioId}/holdings/${holdingId}`),
  importCsv: (id: string, file: File) => {
    const formData = new FormData();
    formData.append("file", file);
    return api.post(`/portfolio/${id}/import`, formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
  },
  analytics: (id: string) => api.get(`/portfolio/${id}/analytics`),
};

// ─── Research ───────────────────────────────────────────────

export const researchApi = {
  sentiment: (symbol: string) =>
    api.get(`/research/sentiment/${symbol}`),
  news: (params?: { symbol?: string; limit?: number }) =>
    api.get("/research/news", { params }),
  report: (symbol: string) =>
    api.post(`/research/report/${symbol}`),
  getReport: (symbol: string) =>
    api.get(`/research/report/${symbol}`),
  redFlags: (symbol: string) =>
    api.get(`/research/red-flags/${symbol}`),
};
