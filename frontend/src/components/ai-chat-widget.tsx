"use client";

import { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  MessageCircle,
  X,
  Send,
  Sparkles,
  Bot,
  User,
  Loader2,
  Maximize2,
  Minimize2,
} from "lucide-react";

interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp: Date;
}

const suggestions = [
  "What's the PE ratio of RELIANCE?",
  "Compare TCS vs INFY financials",
  "Top gainers in IT sector today",
  "Is HDFC Bank a good buy?",
  "Explain RSI indicator",
  "Show me undervalued large caps",
];

export function AIChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [isExpanded, setIsExpanded] = useState(false);
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      role: "assistant",
      content:
        "Hi! I'm FinSight AI, your equity research assistant. Ask me anything about Indian stocks, financials, or market analysis.",
      timestamp: new Date(),
    },
  ]);
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const mockResponses: Record<string, string> = {
    pe: "**RELIANCE Industries** currently trades at a PE ratio of **28.5x**, which is slightly above its 5-year median of 26.2x.\n\n📊 Key metrics:\n- Market Cap: ₹19.8L Cr\n- EPS (TTM): ₹99.20\n- Forward PE: 25.1x\n\nThe premium reflects strong growth in Jio and retail segments.",
    compare:
      "**TCS vs INFOSYS Comparison:**\n\n| Metric | TCS | Infosys |\n|--------|-----|--------|\n| Revenue | ₹2.41L Cr | ₹1.62L Cr |\n| PAT Margin | 18.8% | 16.2% |\n| PE Ratio | 32.1x | 28.5x |\n| ROE | 48.2% | 32.1% |\n\nTCS leads on profitability, while Infosys offers better valuation.",
    default:
      "That's a great question! Based on my analysis of current market data, here are the key insights:\n\n1. 📈 Market sentiment is cautiously bullish\n2. 🏦 FII flows remain positive at ₹2,450 Cr\n3. 📊 Nifty support at 24,500, resistance at 25,200\n\nWould you like me to dive deeper into any specific aspect?",
  };

  const handleSend = () => {
    if (!input.trim()) return;

    const userMsg: Message = {
      id: Date.now().toString(),
      role: "user",
      content: input,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setIsTyping(true);

    setTimeout(() => {
      const lower = input.toLowerCase();
      let response = mockResponses.default;
      if (lower.includes("pe") || lower.includes("ratio"))
        response = mockResponses.pe;
      if (lower.includes("compare") || lower.includes("vs"))
        response = mockResponses.compare;

      setMessages((prev) => [
        ...prev,
        {
          id: (Date.now() + 1).toString(),
          role: "assistant",
          content: response,
          timestamp: new Date(),
        },
      ]);
      setIsTyping(false);
    }, 1500);
  };

  return (
    <>
      {/* Floating Button */}
      <AnimatePresence>
        {!isOpen && (
          <motion.button
            initial={{ scale: 0, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            exit={{ scale: 0, opacity: 0 }}
            onClick={() => setIsOpen(true)}
            className="fixed bottom-6 right-6 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-gradient-to-r from-blue-500 to-violet-500 shadow-lg shadow-blue-500/25 transition-all hover:scale-110 hover:shadow-blue-500/40"
          >
            <MessageCircle className="h-6 w-6 text-white" />
            <span className="absolute -top-1 -right-1 flex h-4 w-4 items-center justify-center rounded-full bg-emerald-400 text-[8px] font-bold text-black">
              AI
            </span>
          </motion.button>
        )}
      </AnimatePresence>

      {/* Chat Panel */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            transition={{ type: "spring", damping: 25 }}
            className={`fixed z-50 ${
              isExpanded
                ? "inset-4 md:inset-8"
                : "bottom-6 right-6 w-[380px] h-[560px]"
            } flex flex-col rounded-2xl border border-white/[0.08] bg-[#0a0a1a]/95 backdrop-blur-xl shadow-2xl shadow-black/50`}
          >
            {/* Header */}
            <div className="flex items-center justify-between border-b border-white/[0.06] px-4 py-3">
              <div className="flex items-center gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-blue-500 to-violet-500">
                  <Sparkles className="h-4 w-4 text-white" />
                </div>
                <div>
                  <div className="text-sm font-semibold text-white">
                    FinSight AI
                  </div>
                  <div className="flex items-center gap-1 text-[10px] text-emerald-400">
                    <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" />
                    Online
                  </div>
                </div>
              </div>
              <div className="flex items-center gap-1">
                <button
                  onClick={() => setIsExpanded(!isExpanded)}
                  className="rounded-lg p-1.5 text-white/30 hover:bg-white/[0.05] hover:text-white/60"
                >
                  {isExpanded ? (
                    <Minimize2 className="h-4 w-4" />
                  ) : (
                    <Maximize2 className="h-4 w-4" />
                  )}
                </button>
                <button
                  onClick={() => {
                    setIsOpen(false);
                    setIsExpanded(false);
                  }}
                  className="rounded-lg p-1.5 text-white/30 hover:bg-white/[0.05] hover:text-white/60"
                >
                  <X className="h-4 w-4" />
                </button>
              </div>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4 no-scrollbar">
              {messages.map((msg) => (
                <div
                  key={msg.id}
                  className={`flex gap-2 ${
                    msg.role === "user" ? "flex-row-reverse" : "flex-row"
                  }`}
                >
                  <div
                    className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-lg ${
                      msg.role === "user"
                        ? "bg-blue-500/10 text-blue-400"
                        : "bg-violet-500/10 text-violet-400"
                    }`}
                  >
                    {msg.role === "user" ? (
                      <User className="h-3.5 w-3.5" />
                    ) : (
                      <Bot className="h-3.5 w-3.5" />
                    )}
                  </div>
                  <div
                    className={`max-w-[80%] rounded-2xl px-3.5 py-2.5 text-sm leading-relaxed ${
                      msg.role === "user"
                        ? "bg-blue-500/10 text-white"
                        : "bg-white/[0.04] text-white/80"
                    }`}
                  >
                    <div className="whitespace-pre-wrap">{msg.content}</div>
                    <div
                      className={`mt-1 text-[9px] ${
                        msg.role === "user"
                          ? "text-blue-400/40 text-right"
                          : "text-white/20"
                      }`}
                    >
                      {msg.timestamp.toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </div>
                  </div>
                </div>
              ))}

              {isTyping && (
                <div className="flex gap-2">
                  <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-violet-500/10 text-violet-400">
                    <Bot className="h-3.5 w-3.5" />
                  </div>
                  <div className="rounded-2xl bg-white/[0.04] px-4 py-3">
                    <div className="flex items-center gap-1">
                      <Loader2 className="h-3 w-3 animate-spin text-violet-400" />
                      <span className="text-xs text-white/30">
                        Analyzing...
                      </span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            {/* Suggestions */}
            {messages.length <= 1 && (
              <div className="px-4 pb-2">
                <div className="text-[10px] font-medium uppercase text-white/20 mb-2">
                  Suggested
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {suggestions.slice(0, 4).map((s) => (
                    <button
                      key={s}
                      onClick={() => {
                        setInput(s);
                      }}
                      className="rounded-lg border border-white/[0.06] bg-white/[0.02] px-2.5 py-1.5 text-[11px] text-white/40 transition-colors hover:bg-white/[0.05] hover:text-white/60"
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Input */}
            <div className="border-t border-white/[0.06] p-3">
              <div className="flex items-center gap-2 rounded-xl border border-white/[0.06] bg-white/[0.02] px-3 py-2 focus-within:border-blue-500/30">
                <input
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={(e) => e.key === "Enter" && handleSend()}
                  placeholder="Ask about any stock..."
                  className="flex-1 bg-transparent text-sm text-white placeholder:text-white/20 outline-none"
                />
                <button
                  onClick={handleSend}
                  disabled={!input.trim()}
                  className="flex h-7 w-7 items-center justify-center rounded-lg bg-gradient-to-r from-blue-500 to-violet-500 text-white disabled:opacity-30 transition-opacity"
                >
                  <Send className="h-3.5 w-3.5" />
                </button>
              </div>
              <div className="mt-1.5 text-center text-[9px] text-white/15">
                AI responses are for informational purposes only
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
