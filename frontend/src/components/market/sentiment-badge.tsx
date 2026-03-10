import { Badge } from "@/components/ui/badge";

interface SentimentBadgeProps {
  score: number;
  label?: string;
}

export function SentimentBadge({ score, label }: SentimentBadgeProps) {
  let variant: "gain" | "loss" | "warning" | "secondary" = "secondary";
  let text = label || "Neutral";

  if (score >= 0.6) {
    variant = "gain";
    text = label || "Bullish";
  } else if (score >= 0.3) {
    variant = "gain";
    text = label || "Slightly Bullish";
  } else if (score <= -0.6) {
    variant = "loss";
    text = label || "Bearish";
  } else if (score <= -0.3) {
    variant = "loss";
    text = label || "Slightly Bearish";
  } else {
    variant = "warning";
    text = label || "Neutral";
  }

  return <Badge variant={variant}>{text}</Badge>;
}
