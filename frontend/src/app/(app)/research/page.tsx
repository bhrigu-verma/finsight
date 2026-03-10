"use client";

import { useState } from "react";
import { useNews, useSentiment, useGenerateReport, useResearchReport } from "@/hooks/use-research";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { SentimentBadge } from "@/components/market/sentiment-badge";
import { PageSkeleton } from "@/components/shared/loading";
import {
  Newspaper,
  Brain,
  FileText,
  Search,
  ExternalLink,
  TrendingUp,
  TrendingDown,
  Minus,
} from "lucide-react";
import { timeAgo, truncate, cn } from "@/lib/utils";

export default function ResearchPage() {
  const [symbol, setSymbol] = useState("");
  const [activeSymbol, setActiveSymbol] = useState("");
  const { data: news, isLoading: newsLoading } = useNews(undefined, 20);
  const { data: sentiment } = useSentiment(activeSymbol);
  const { data: report } = useResearchReport(activeSymbol);
  const generateReport = useGenerateReport();

  const handleSearch = () => {
    if (symbol.trim()) {
      setActiveSymbol(symbol.trim().toUpperCase());
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Research</h1>
        <p className="text-sm text-muted-foreground">
          AI-powered sentiment analysis, news, and research reports
        </p>
      </div>

      {/* Symbol Search */}
      <Card>
        <CardContent className="p-4">
          <div className="flex gap-2">
            <Input
              placeholder="Enter stock symbol (e.g. TCS, RELIANCE)…"
              value={symbol}
              onChange={(e) => setSymbol(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSearch()}
            />
            <Button onClick={handleSearch}>
              <Search className="mr-2 h-4 w-4" /> Analyze
            </Button>
          </div>
        </CardContent>
      </Card>

      {activeSymbol && (
        <div className="space-y-6">
          {/* Sentiment Card */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Brain className="h-5 w-5 text-blue-500" />
                Sentiment Analysis — {activeSymbol}
              </CardTitle>
            </CardHeader>
            <CardContent>
              {sentiment ? (
                <div className="grid grid-cols-1 gap-6 sm:grid-cols-3">
                  <div className="text-center">
                    <p className="text-xs text-muted-foreground uppercase tracking-wide">
                      Overall Score
                    </p>
                    <p className="mt-2 text-4xl font-bold">
                      {((sentiment.score || 0) * 100).toFixed(0)}
                    </p>
                    <div className="mt-2">
                      <SentimentBadge
                        score={sentiment.score || 0}
                        label={sentiment.label}
                      />
                    </div>
                  </div>
                  <div className="text-center">
                    <p className="text-xs text-muted-foreground uppercase tracking-wide">
                      Positive
                    </p>
                    <div className="mt-2 flex items-center justify-center gap-2">
                      <TrendingUp className="h-5 w-5 text-gain" />
                      <span className="text-2xl font-bold text-gain">
                        {((sentiment.positive || 0) * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                  <div className="text-center">
                    <p className="text-xs text-muted-foreground uppercase tracking-wide">
                      Negative
                    </p>
                    <div className="mt-2 flex items-center justify-center gap-2">
                      <TrendingDown className="h-5 w-5 text-loss" />
                      <span className="text-2xl font-bold text-loss">
                        {((sentiment.negative || 0) * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                </div>
              ) : (
                <p className="py-6 text-center text-sm text-muted-foreground">
                  Loading sentiment data…
                </p>
              )}
            </CardContent>
          </Card>

          {/* Generate Report */}
          <Card>
            <CardHeader className="flex flex-row items-center justify-between">
              <CardTitle className="flex items-center gap-2">
                <FileText className="h-5 w-5 text-blue-500" />
                AI Research Report
              </CardTitle>
              <Button
                size="sm"
                onClick={() => generateReport.mutate(activeSymbol)}
                disabled={generateReport.isPending}
              >
                {generateReport.isPending
                  ? "Generating…"
                  : "Generate Report"}
              </Button>
            </CardHeader>
            <CardContent>
              {report || generateReport.data ? (
                <div className="prose prose-invert prose-sm max-w-none">
                  <p className="whitespace-pre-wrap text-sm leading-relaxed text-muted-foreground">
                    {report?.executive_summary ||
                      generateReport.data?.executive_summary ||
                      ""}
                  </p>
                  {(report?.bull_thesis || generateReport.data?.bull_thesis) && (
                    <div className="mt-4">
                      <h4 className="text-sm font-semibold text-green-500">Bull Thesis</h4>
                      <p className="whitespace-pre-wrap text-sm text-muted-foreground">
                        {report?.bull_thesis || generateReport.data?.bull_thesis}
                      </p>
                    </div>
                  )}
                  {(report?.bear_thesis || generateReport.data?.bear_thesis) && (
                    <div className="mt-4">
                      <h4 className="text-sm font-semibold text-red-500">Bear Thesis</h4>
                      <p className="whitespace-pre-wrap text-sm text-muted-foreground">
                        {report?.bear_thesis || generateReport.data?.bear_thesis}
                      </p>
                    </div>
                  )}
                </div>
              ) : (
                <p className="py-6 text-center text-sm text-muted-foreground">
                  Click "Generate Report" to create an AI-powered research report
                </p>
              )}
            </CardContent>
          </Card>
        </div>
      )}

      {/* News Feed */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Newspaper className="h-5 w-5 text-blue-500" />
            Market News
          </CardTitle>
        </CardHeader>
        <CardContent>
          {newsLoading ? (
            <PageSkeleton />
          ) : (
            <div className="space-y-3">
              {news?.map((article: any, i: number) => (
                <a
                  key={i}
                  href={article.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-start gap-3 rounded-lg border border-border p-4 transition-colors hover:bg-accent"
                >
                  <div className="flex-1 min-w-0">
                    <p className="font-medium text-sm">{article.title}</p>
                    {article.summary && (
                      <p className="mt-1 text-xs text-muted-foreground line-clamp-2">
                        {article.summary}
                      </p>
                    )}
                    <div className="mt-2 flex items-center gap-3 text-xs text-muted-foreground">
                      <span>{article.source}</span>
                      <span>·</span>
                      <span>{timeAgo(article.published_at)}</span>
                      {article.sentiment_score !== undefined && (
                        <>
                          <span>·</span>
                          <SentimentBadge score={article.sentiment_score} />
                        </>
                      )}
                    </div>
                  </div>
                  <ExternalLink className="mt-1 h-4 w-4 flex-shrink-0 text-muted-foreground" />
                </a>
              )) || (
                <p className="py-8 text-center text-sm text-muted-foreground">
                  No news available
                </p>
              )}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
