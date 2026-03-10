"use client";

import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { useState } from "react";
import { Toaster } from "react-hot-toast";
import { AIChatWidget } from "@/components/ai-chat-widget";

export function Providers({ children }: { children: React.ReactNode }) {
  const [queryClient] = useState(
    () =>
      new QueryClient({
        defaultOptions: {
          queries: {
            staleTime: 30 * 1000, // 30s — market data refreshes frequently
            retry: 2,
            refetchOnWindowFocus: false,
          },
        },
      })
  );

  return (
    <QueryClientProvider client={queryClient}>
      {children}
      <AIChatWidget />
      <Toaster
        position="bottom-right"
        toastOptions={{
          className: "!bg-card !text-card-foreground !border !border-border",
          duration: 4000,
        }}
      />
    </QueryClientProvider>
  );
}
