import { cn } from "@/lib/utils";
import { Card, CardContent } from "@/components/ui/card";
import { LucideIcon } from "lucide-react";

interface StatCardProps {
  title: string;
  value: string;
  subtitle?: string;
  icon?: LucideIcon;
  trend?: "up" | "down" | "neutral";
  className?: string;
}

export function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
  trend,
  className,
}: StatCardProps) {
  return (
    <Card className={cn("relative overflow-hidden", className)}>
      <CardContent className="p-4">
        <div className="flex items-center justify-between">
          <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
            {title}
          </p>
          {Icon && (
            <Icon
              className={cn(
                "h-4 w-4",
                trend === "up" && "text-gain",
                trend === "down" && "text-loss",
                trend === "neutral" && "text-muted-foreground"
              )}
            />
          )}
        </div>
        <p className="mt-2 text-2xl font-bold">{value}</p>
        {subtitle && (
          <p
            className={cn(
              "mt-1 text-xs",
              trend === "up" && "text-gain",
              trend === "down" && "text-loss",
              !trend && "text-muted-foreground"
            )}
          >
            {subtitle}
          </p>
        )}
      </CardContent>
    </Card>
  );
}
