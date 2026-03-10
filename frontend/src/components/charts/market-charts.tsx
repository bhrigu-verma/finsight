"use client";

import { cn } from "@/lib/utils";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Legend,
} from "recharts";

const COLORS = [
  "#3b82f6",
  "#22c55e",
  "#f59e0b",
  "#ef4444",
  "#8b5cf6",
  "#06b6d4",
  "#ec4899",
  "#10b981",
];

interface FiiDiiChartProps {
  data: {
    fii_buy: number;
    fii_sell: number;
    fii_net: number;
    dii_buy: number;
    dii_sell: number;
    dii_net: number;
  };
  className?: string;
}

export function FiiDiiChart({ data, className }: FiiDiiChartProps) {
  const chartData = [
    { name: "FII", Buy: data.fii_buy, Sell: -data.fii_sell, Net: data.fii_net },
    { name: "DII", Buy: data.dii_buy, Sell: -data.dii_sell, Net: data.dii_net },
  ];

  return (
    <div className={cn("h-64", className)}>
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.06)" />
          <XAxis dataKey="name" tick={{ fill: "#9ca3af", fontSize: 12 }} />
          <YAxis tick={{ fill: "#9ca3af", fontSize: 12 }} />
          <Tooltip
            contentStyle={{
              backgroundColor: "hsl(222.2 84% 4.9%)",
              border: "1px solid hsl(217.2 32.6% 17.5%)",
              borderRadius: "8px",
              color: "#fff",
            }}
          />
          <Bar dataKey="Buy" fill="#22c55e" radius={[4, 4, 0, 0]} />
          <Bar dataKey="Sell" fill="#ef4444" radius={[4, 4, 0, 0]} />
          <Bar dataKey="Net" fill="#3b82f6" radius={[4, 4, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

interface ShareholdingChartProps {
  data: Array<{ name: string; value: number }>;
  className?: string;
}

export function ShareholdingPieChart({ data, className }: ShareholdingChartProps) {
  return (
    <div className={cn("h-64", className)}>
      <ResponsiveContainer width="100%" height="100%">
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={90}
            paddingAngle={2}
            dataKey="value"
          >
            {data.map((_, i) => (
              <Cell key={i} fill={COLORS[i % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip
            contentStyle={{
              backgroundColor: "hsl(222.2 84% 4.9%)",
              border: "1px solid hsl(217.2 32.6% 17.5%)",
              borderRadius: "8px",
              color: "#fff",
            }}
            formatter={(value: number) => `${value.toFixed(2)}%`}
          />
          <Legend
            formatter={(value) => (
              <span className="text-xs text-muted-foreground">{value}</span>
            )}
          />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
