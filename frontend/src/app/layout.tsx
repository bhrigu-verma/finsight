import { cn } from "@/lib/utils";
import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import "./globals.css";
import { Providers } from "@/providers/providers";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const jetbrains = JetBrains_Mono({
  subsets: ["latin"],
  variable: "--font-jetbrains",
});

export const metadata: Metadata = {
  title: "FinSight — India Market Intelligence",
  description:
    "AI-powered Indian equity research platform. Real-time NSE/BSE data, FII/DII flows, smart screeners, and sentiment analysis.",
  keywords: [
    "Indian stock market",
    "NSE",
    "BSE",
    "FII DII",
    "equity research",
    "stock screener",
    "sentiment analysis",
  ],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark" suppressHydrationWarning>
      <body
        className={cn(
          inter.variable,
          jetbrains.variable,
          "font-sans antialiased min-h-screen bg-background"
        )}
      >
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
