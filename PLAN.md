# 🇮🇳 FinSight India — AI-Powered Financial Intelligence Platform

> **The Bloomberg Terminal for India's 100M+ retail investors.**
>
> FinSight is an AI-native financial research platform purpose-built for Indian markets — ingesting live NSE/BSE data, SEBI filings, MCA disclosures, RBI policy signals, earnings call transcripts, and vernacular financial news — to produce institutional-quality research that was previously locked behind ₹15L/year Bloomberg terminals.

---

## 📌 Why India? Why Now?

### The $100M ARR Thesis

1. **100M+ demat accounts** opened post-COVID (NSE data). Most have ZERO research tools beyond WhatsApp tips.
2. **No Indian Bloomberg exists.** Existing tools (Screener.in, Trendlyne, Tijori) are feature-poor, no AI, no real-time analysis.
3. **SEBI's regulatory push** for transparency means more public data than ever — but it's scattered across 15+ websites.
4. **India-specific complexity:** Promoter pledging, related-party transactions, FII/DII flows, RBI monetary policy — none of this is understood by US-trained AI models.
5. **Pricing arbitrage:** Bloomberg costs ₹15L/year. We charge ₹999/month for 80% of the intelligence. Even 1% conversion of demat holders = ₹12,000 Cr TAM.
6. **UPI-native billing:** India's payment infra means frictionless subscription at ₹99-₹2999/month tiers.

### Competitive Landscape

| Tool | Weakness We Exploit |
|------|---------------------|
| Screener.in | No AI, no real-time, no sentiment, no RAG |
| Trendlyne | Basic screeners, no deep analysis, no earnings call AI |
| Tijori Finance | Good data but no AI layer, no real-time alerts |
| Smallcase | Portfolio product, not research tool |
| Bloomberg/Refinitiv | ₹15L/year, US-focused, overkill for Indian retail |
| ChatGPT/Perplexity | No real-time market data, hallucinates financials |

### Revenue Model (Path to ₹830Cr / $100M ARR)

```
Tier 1: Free (Acquisition)
  - 5 company analyses/month
  - Basic market dashboard
  - Delayed data (15 min)
  - Target: 5M users

Tier 2: Pro — ₹999/month ($12/yr)
  - Unlimited analyses
  - Real-time data
  - AI research reports
  - Custom alerts (10)
  - Target: 500K users → ₹600Cr ARR

Tier 3: Premium — ₹2,999/month ($36/yr)
  - Everything in Pro
  - Portfolio AI advisor
  - Bulk analysis (50 companies)
  - API access
  - Priority inference
  - Target: 100K users → ₹360Cr ARR

Tier 4: Institutional — Custom pricing
  - White-label API
  - Compliance dashboards
  - Bulk SEBI filing analysis
  - Target: 500 firms → ₹50Cr ARR

Total: ~₹1,010Cr ($120M+ ARR)
```

---

## 🏗️ What Makes This a Game-Changer (Not Another Wrapper)

### 1. **India-Specific Financial Intelligence**
- **Promoter Analysis Engine:** Track promoter pledging, insider transactions (SAST regulations), promoter salary vs company earnings ratio — the #1 red flag Indian investors care about.
- **FII/DII Flow Intelligence:** Real-time tracking of foreign and domestic institutional flows with AI-generated impact analysis.
- **RBI Policy Decoder:** Automatic analysis of RBI monetary policy statements, credit policy impact on rate-sensitive sectors.
- **SEBI Order Scanner:** Parse SEBI adjudication orders, settlement orders — flag companies with regulatory risk.
- **Related Party Transaction (RPT) Analyzer:** The biggest fraud signal in Indian markets. AI parses annual reports to flag suspicious RPTs.
- **GST & Tax Impact Modeler:** When GST rates change, instantly analyze sector-level impact.

### 2. **Data Sources (India-Specific)**

```
PRIMARY MARKET DATA:
  ├── NSE India API (nse-api) — Real-time prices, indices, derivatives
  ├── BSE India API — Real-time prices, corporate actions
  ├── NSE FII/DII data — Daily institutional flow data
  ├── MCX — Commodity prices (Gold, Crude, relevant to many Indian cos)
  └── India VIX — Volatility index

REGULATORY & FILINGS:
  ├── BSE Corporate Filings — Board meetings, results, announcements
  ├── NSE Corporate Announcements — Real-time disclosures
  ├── SEBI EDGAR (EDIFAR) — Annual reports, prospectuses
  ├── MCA (Ministry of Corporate Affairs) — Company master data, charges, directors
  ├── RBI — Policy statements, banking data, forex reserves
  ├── SEBI — Mutual fund data, FPI data, enforcement orders
  └── Stock Exchange Circulars — NSE/BSE regulatory circulars

FINANCIAL DATA:
  ├── Company Annual Reports (PDF parsing with vision models)
  ├── Quarterly Results (BSE/NSE structured data)
  ├── Credit Ratings (CRISIL, ICRA, CARE, India Ratings)
  ├── Mutual Fund Holdings (AMFI data)
  └── Shareholding Patterns (quarterly, BSE)

NEWS & SENTIMENT:
  ├── MoneyControl — Largest Indian financial news
  ├── Economic Times / LiveMint — Business news
  ├── CNBC TV18 — Market commentary
  ├── Business Standard — Policy analysis
  ├── Pulse by Zerodha — Aggregated news
  ├── Twitter/X Indian FinTwit — Retail sentiment
  └── Vernacular News (Hindi, Tamil, Telugu, Marathi financial news)

EARNINGS & TRANSCRIPTS:
  ├── BSE Corp Filings → Earnings call audio links
  ├── YouTube earnings call recordings (Indian companies)
  ├── Whisper-based transcription pipeline
  └── Concall transcript archives
```

### 3. **The "Aha" Features That Drive Virality**

1. **"Red Flag Scanner"** — Paste any company name, get instant red flags:
   - Promoter pledging >50%? 🚩
   - Auditor changed 3 times in 5 years? 🚩
   - Related party transactions >20% of revenue? 🚩
   - Debt-to-equity suddenly spiked? 🚩
   - SEBI orders against promoters? 🚩

2. **"Concall in 60 Seconds"** — Upload or auto-fetch earnings call → Get:
   - Management tone analysis (confident/defensive/evasive)
   - Forward guidance extracted as bullet points
   - Questions management dodged (!)
   - Comparison with previous quarter's promises vs delivery

3. **"Portfolio X-Ray"** — Import from Zerodha/Groww/AngelOne via CSV:
   - Sector concentration risk
   - Promoter quality score across portfolio
   - "If RBI raises rates 50bps, your portfolio drops X%"
   - Hidden correlations between holdings

4. **"Smart Screener"** — Natural language stock screening:
   - "Show me profitable IT companies with low debt and growing dividends"
   - "Companies where promoter increased stake last 3 quarters"
   - "Mid-caps with ROE > 20% and PE < industry average"
   - Translates to actual financial filters + AI ranking

5. **"Regulatory Pulse"** — Real-time feed:
   - SEBI circular → AI explains impact on your holdings
   - RBI policy → Rate-sensitive stocks in your portfolio flagged
   - GST council decision → Sector impact analysis

---

## 🧠 AI/ML Strategy (India-Tuned)

### Model 1: Indian Financial Sentiment (FinBERT-Hindi)

**Why custom training:** Indian financial text has unique characteristics:
- "Promoter ne 5% stake pledge kiya" → **Bearish** (code-mixed Hindi-English)
- "SEBI ne penalty lagayi" → **Bearish**  
- "Company ne bonus shares announce kiye" → **Bullish** (Indian retail loves bonuses)
- "FII selling continues" → **Bearish** (India-specific signal)
- "RBI holds rates steady" → **Neutral-Bullish** (context-dependent)
- "Quarterly results mein revenue 15% badha" → **Bullish** (Hindi financial text)

```
Base: ProsusAI/finbert → Further fine-tune on Indian financial corpus

Training Data:
  1. Indian financial news headlines (MoneyControl, ET) — 50K labeled
  2. Indian FinTwit tweets with market reactions as labels — 100K
  3. BSE/NSE corporate announcements + next-day returns as proxy labels — 200K
  4. Hindi/Hinglish financial text from social media — 30K
  5. Earnings call transcript paragraphs + stock reaction — 20K

Enhanced Indian Labels:
  - Sentiment: Bullish / Bearish / Neutral
  - Aspect: Revenue, Promoter, Regulation, Management, Sector, Macro
  - India-specific signals: FII/DII, RBI, SEBI, Promoter, Government Policy
  - Confidence: 0.0-1.0
  - Market cap context: Large-cap vs Mid-cap vs Small-cap (sentiment impact differs)
```

### Model 2: Indian Financial Analyst (Llama 3.1 8B, QLoRA)

Fine-tuned to generate research reports in the style of Indian brokerage houses (Motilal Oswal, ICICI Direct, HDFC Securities).

```
Training Data:
  1. Indian brokerage research reports (publicly available PDFs) → 10K pairs
  2. SEBI filing summaries (annual report → key takeaways) → 15K pairs
  3. Indian earnings call → structured analysis → 10K pairs
  4. Indian market Q&A (complex questions about Indian markets) → 25K pairs

Output Format (Indian Research Report Style):
  {
    "company_overview": "Infosys Ltd (INFY) — IT Services",
    "cmp": "₹1,892",
    "target_price": "₹2,150",
    "recommendation": "BUY",
    "financial_highlights": {
      "revenue": {"value": "₹39,626 Cr", "yoy": "+4.4%", "qoq": "+1.7%"},
      "pat": {"value": "₹6,506 Cr", "yoy": "+7.1%"},
      "eps": {"value": "₹15.68", "yoy": "+7.3%"},
      "roe": "31.8%",
      "debt_to_equity": "0.11"
    },
    "promoter_analysis": {
      "holding": "14.78%",
      "pledge": "0%",
      "change_3q": "-0.02%"
    },
    "bull_case": [...],
    "bear_case": [...],
    "key_risks": ["INR appreciation", "US visa policy", "Client concentration"],
    "peer_comparison": {...},
    "valuation": {"pe": 28.5, "sector_avg_pe": 25.3, "peg": 1.8}
  }
```

### RAG System (India-Optimized)

- **SEBI filing parser:** Indian annual reports have different structure than US 10-Ks
- **BSE announcement categorizer:** 50+ announcement types, each parsed differently
- **Hindi/Hinglish support:** Query in Hindi, retrieve English documents, respond in user's language
- **India-specific entity recognition:** CIN numbers, BSE/NSE codes, ISIN, PAN-linked entities
- **Regulatory cross-reference:** Link SEBI orders to company filings to stock price impact

---

## 🎨 Frontend Design Philosophy

### YC-Startup DNA (Not Generic AI Wrapper)

**Design Principles:**
1. **Speed is a feature.** Dashboard loads in <1s. No spinners. Optimistic UI everywhere.
2. **Information density.** Bloomberg-level data density with consumer-grade UX. No wasted whitespace.
3. **Dark mode first.** Financial professionals work in dark mode. Period.
4. **Real charts, real data.** TradingView Lightweight Charts for price data. Recharts/Tremor for analytics.
5. **Keyboard-first.** Cmd+K command palette for power users. Vim-like navigation.
6. **Mobile-responsive.** 60% of Indian investors check markets on mobile.

### UI Component Strategy

```
Primary: shadcn/ui (headless, accessible, customizable)
  - All data tables, forms, dialogs, sheets, command palette
  - Consistent design tokens, dark mode, responsive

Accent: Aceternity UI (wow-factor components)
  - Landing page hero (spotlight effect, moving borders)
  - Feature cards (3D tilt, glowing borders)
  - Testimonial carousel (infinite marquee)
  - Background beams, sparkles, text effects
  - NOT used in core app (too flashy for daily use)

Charts: 
  - TradingView Lightweight Charts — Price charts, candlesticks
  - Recharts — Financial ratios, sentiment timelines, sector allocation
  - Tremor (by Blocks) — Dashboard metric cards, bar charts, sparklines

Tables:
  - TanStack Table + shadcn — Screener results, financial data tables
  - Virtual scrolling for 5000+ row screener results
```

### Key Pages

```
1. DASHBOARD (/)
   ├── Market Overview (Nifty, Sensex, Bank Nifty, VIX — live)
   ├── Portfolio Summary (if connected)
   ├── AI-Generated Market Brief (daily, auto-generated)
   ├── Trending Stocks (most analyzed, biggest movers)
   ├── Recent Alerts (your watchlist activity)
   └── FII/DII Flow Summary (daily, with trend chart)

2. COMPANY DEEP DIVE (/company/:symbol)
   ├── Price Chart (TradingView, candlestick + volume)
   ├── AI Research Summary (generated on-demand or cached)
   ├── Financial Statements (P&L, Balance Sheet, Cash Flow — interactive)
   ├── Promoter & Shareholding Pattern (quarterly trend)
   ├── Red Flag Scanner Results
   ├── Recent News + Sentiment Timeline
   ├── Earnings Call Summaries (latest + historical)
   ├── Peer Comparison Table
   ├── SEBI/Regulatory History
   └── Analyst Consensus (if available)

3. SMART SCREENER (/screener)
   ├── Natural Language Input ("profitable IT companies with low debt")
   ├── Filter Builder (drag-drop financial filters)
   ├── Results Table (sortable, exportable, 5000+ companies)
   ├── AI Ranking Explanation
   └── Save & Share Screens

4. EARNINGS ANALYZER (/earnings)
   ├── Upcoming Earnings Calendar
   ├── Recent Earnings + AI Summary
   ├── Concall Transcript Viewer with AI annotations
   ├── Management Tone Analysis (confidence meter)
   └── Guidance Tracker (promised vs delivered, quarterly)

5. PORTFOLIO X-RAY (/portfolio)
   ├── Import from Zerodha/Groww/Angel CSV
   ├── Sector Allocation Donut Chart
   ├── Risk Heatmap
   ├── Promoter Quality Score (portfolio-level)
   ├── "What If" Scenarios (rate hike, INR depreciation, etc.)
   └── AI Rebalancing Suggestions

6. RESEARCH CHAT (/chat)
   ├── ChatGPT-like interface
   ├── Financial context always loaded (RAG)
   ├── Can reference specific companies, filings, data
   ├── Generates tables, charts inline
   ├── Export to PDF research report
   └── Conversation history

7. REGULATORY PULSE (/regulatory)
   ├── Real-time SEBI/RBI/MCA feed
   ├── AI Impact Analysis per circular
   ├── Portfolio Impact Alert
   └── Historical regulatory timeline

8. LANDING PAGE (marketing)
   ├── Aceternity UI hero section
   ├── Live demo widget (type any company, see instant analysis)
   ├── Social proof (user count, analyses generated)
   ├── Pricing table
   ├── YC-style "Built by [founders]" footer
   └── Waitlist / Sign up with Google
```

---

## 🏛️ Technical Architecture

### Stack Decisions (with rationale)

```
FRONTEND:
  ├── Next.js 14 (App Router) — SSR for SEO, RSC for performance
  ├── TypeScript — Non-negotiable for production
  ├── shadcn/ui + Aceternity UI — Premium look without design team
  ├── TanStack Query — Server state management, caching, optimistic updates
  ├── Zustand — Client state (minimal, most state is server state)
  ├── TradingView Lightweight Charts — Industry-standard financial charts
  ├── Recharts — Dashboard analytics charts
  └── Tailwind CSS — Utility-first, dark mode, responsive

BACKEND:
  ├── Python 3.12 + FastAPI — Async, typed, fast, ML ecosystem
  ├── Pydantic v2 — Request/response validation (critical for financial data)
  ├── SQLAlchemy 2.0 + Alembic — ORM + migrations (async mode)
  ├── Celery + Redis — Background task processing (analysis jobs)
  ├── WebSockets (FastAPI native) — Real-time price streaming
  └── Structlog — Structured logging (essential for debugging)

DATA:
  ├── PostgreSQL 16 — Primary database (users, companies, filings)
  ├── TimescaleDB — Time-series extension (market data, sentiment history)
  ├── Redis 7 — Cache + Pub/Sub + Streams + Rate limiting
  ├── Qdrant — Vector database (financial document embeddings)
  └── MinIO (S3-compatible) — PDF storage, report storage

AI/ML:
  ├── Fine-tuned FinBERT — Sentiment analysis (<5ms inference)
  ├── Fine-tuned Llama 3.1 8B — Research report generation
  ├── vLLM — Model serving (batched inference, PagedAttention)
  ├── sentence-transformers — Document embedding
  ├── Whisper — Earnings call transcription
  └── LangChain (minimal) — Only for RAG orchestration, not as framework

INFRA:
  ├── Docker + Docker Compose — One-click local dev
  ├── GitHub Actions — CI/CD
  ├── Nginx — Reverse proxy, SSL termination
  └── Prometheus + Grafana — Monitoring
```

### System Architecture Diagram

```
                         ┌─────────────────────┐
                         │   Nginx (Reverse     │
                         │   Proxy + SSL)       │
                         └──────────┬───────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
                    ▼               ▼               ▼
         ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
         │  Next.js App  │ │  FastAPI     │ │  WebSocket   │
         │  (Frontend)   │ │  (REST API)  │ │  Server      │
         │  Port: 3000   │ │  Port: 8000  │ │  Port: 8001  │
         └──────────────┘ └──────┬───────┘ └──────┬───────┘
                                 │               │
                    ┌────────────┼───────────────┤
                    │            │               │
                    ▼            ▼               ▼
         ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
         │  Celery       │ │  Redis       │ │  PostgreSQL  │
         │  Workers (x4) │ │  (Cache +    │ │  + Timescale │
         │               │ │   Streams)   │ │              │
         └───────┬──────┘ └──────────────┘ └──────────────┘
                 │
        ┌────────┼────────┐
        │        │        │
        ▼        ▼        ▼
 ┌───────────┐ ┌─────┐ ┌──────────────┐
 │  vLLM     │ │Qdrant│ │  MinIO       │
 │  (LLM     │ │(Vec- │ │  (Object     │
 │  Serving) │ │ tors)│ │   Storage)   │
 └───────────┘ └─────┘ └──────────────┘
```

### Data Pipeline Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   DATA COLLECTORS                         │
│                   (Celery Beat — Scheduled Tasks)         │
│                                                          │
│  ┌─────────────────┐  Every 30s during market hours      │
│  │ NSE/BSE Price   │──────────────────────────────┐     │
│  │ Collector       │                              │     │
│  └─────────────────┘                              │     │
│                                                    │     │
│  ┌─────────────────┐  Every 5 min                  │     │
│  │ Corporate       │──────────────────────────┐   │     │
│  │ Announcements   │                          │   │     │
│  └─────────────────┘                          │   │     │
│                                                │   │     │
│  ┌─────────────────┐  Every 15 min             │   │     │
│  │ News Aggregator │──────────────────────┐   │   │     │
│  │ (MC, ET, etc.)  │                      │   │   │     │
│  └─────────────────┘                      │   │   │     │
│                                            │   │   │     │
│  ┌─────────────────┐  Every 1 hour         │   │   │     │
│  │ FII/DII Flow    │────────────────┐     │   │   │     │
│  │ Tracker         │                │     │   │   │     │
│  └─────────────────┘                │     │   │   │     │
│                                      │     │   │   │     │
│  ┌─────────────────┐  Daily          │     │   │   │     │
│  │ SEBI/RBI/MCA    │──────────┐     │     │   │   │     │
│  │ Filing Crawler   │          │     │     │   │   │     │
│  └─────────────────┘          │     │     │   │   │     │
└───────────────────────────────┼─────┼─────┼───┼───┼─────┘
                                │     │     │   │   │
                                ▼     ▼     ▼   ▼   ▼
                         ┌─────────────────────────────┐
                         │     Redis Streams            │
                         │     (Event Bus)              │
                         │                              │
                         │  Channels:                   │
                         │  • market.price.{symbol}     │
                         │  • corporate.announcement    │
                         │  • news.article              │
                         │  • institutional.flow        │
                         │  • regulatory.update         │
                         │  • analysis.trigger          │
                         └──────────────┬──────────────┘
                                        │
                         ┌──────────────┼──────────────┐
                         │              │              │
                         ▼              ▼              ▼
                  ┌────────────┐ ┌────────────┐ ┌────────────┐
                  │ Sentiment  │ │ Anomaly    │ │ RAG Index  │
                  │ Processor  │ │ Detector   │ │ Updater    │
                  │            │ │            │ │            │
                  │ Run FinBERT│ │ Z-score,   │ │ Chunk +    │
                  │ on news/   │ │ LSTM,      │ │ Embed new  │
                  │ filings    │ │ statistical│ │ documents  │
                  └────────────┘ └────────────┘ └────────────┘
```

---

## 📂 Project Structure

```
finsight/
├── docker-compose.yml              # One-click full stack
├── docker-compose.dev.yml          # Dev overrides (hot reload, debug)
├── docker-compose.prod.yml         # Production overrides
├── Makefile                        # make dev, make test, make deploy
├── .env.example                    # All env vars documented
├── .github/
│   └── workflows/
│       ├── ci.yml                  # Lint + test on PR
│       ├── cd.yml                  # Deploy on merge to main
│       └── ml-pipeline.yml        # Model training pipeline
│
├── backend/                        # Python FastAPI backend
│   ├── Dockerfile
│   ├── pyproject.toml              # Poetry for dependency management
│   ├── alembic/                    # Database migrations
│   │   ├── alembic.ini
│   │   └── versions/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app factory
│   │   ├── config.py               # Settings via pydantic-settings
│   │   ├── dependencies.py         # Dependency injection
│   │   │
│   │   ├── api/                    # API routes
│   │   │   ├── __init__.py
│   │   │   ├── v1/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── router.py       # v1 router aggregator
│   │   │   │   ├── market.py       # Market data endpoints
│   │   │   │   ├── company.py      # Company analysis endpoints
│   │   │   │   ├── screener.py     # Smart screener endpoints
│   │   │   │   ├── portfolio.py    # Portfolio endpoints
│   │   │   │   ├── research.py     # AI research endpoints
│   │   │   │   ├── filings.py      # Filing analysis endpoints
│   │   │   │   ├── sentiment.py    # Sentiment endpoints
│   │   │   │   ├── alerts.py       # Alert management endpoints
│   │   │   │   ├── earnings.py     # Earnings analysis endpoints
│   │   │   │   ├── auth.py         # Auth endpoints
│   │   │   │   └── ws.py           # WebSocket endpoints
│   │   │   └── middleware/
│   │   │       ├── rate_limiter.py
│   │   │       ├── auth.py
│   │   │       └── error_handler.py
│   │   │
│   │   ├── core/                   # Core business logic
│   │   │   ├── __init__.py
│   │   │   ├── exceptions.py       # Custom exception hierarchy
│   │   │   ├── security.py         # JWT, API keys, auth
│   │   │   ├── events.py           # App startup/shutdown events
│   │   │   └── logging.py          # Structured logging setup
│   │   │
│   │   ├── models/                 # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── base.py             # Base model with common fields
│   │   │   ├── user.py
│   │   │   ├── company.py
│   │   │   ├── filing.py
│   │   │   ├── market_data.py
│   │   │   ├── sentiment.py
│   │   │   ├── portfolio.py
│   │   │   ├── alert.py
│   │   │   ├── analysis.py
│   │   │   └── earnings.py
│   │   │
│   │   ├── schemas/                # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── common.py           # Pagination, error responses
│   │   │   ├── market.py
│   │   │   ├── company.py
│   │   │   ├── screener.py
│   │   │   ├── portfolio.py
│   │   │   ├── research.py
│   │   │   ├── filing.py
│   │   │   ├── sentiment.py
│   │   │   ├── alert.py
│   │   │   └── auth.py
│   │   │
│   │   ├── services/               # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── market_service.py
│   │   │   ├── company_service.py
│   │   │   ├── screener_service.py
│   │   │   ├── portfolio_service.py
│   │   │   ├── research_service.py
│   │   │   ├── filing_service.py
│   │   │   ├── sentiment_service.py
│   │   │   ├── alert_service.py
│   │   │   ├── earnings_service.py
│   │   │   └── auth_service.py
│   │   │
│   │   ├── collectors/             # Data collection pipelines
│   │   │   ├── __init__.py
│   │   │   ├── base.py             # Base collector with retry logic
│   │   │   ├── nse_collector.py    # NSE India data
│   │   │   ├── bse_collector.py    # BSE India data
│   │   │   ├── news_collector.py   # News from multiple sources
│   │   │   ├── filing_collector.py # SEBI/BSE filings
│   │   │   ├── fii_dii_collector.py # Institutional flow data
│   │   │   ├── rbi_collector.py    # RBI policy data
│   │   │   ├── mca_collector.py    # MCA company data
│   │   │   └── earnings_collector.py # Earnings call data
│   │   │
│   │   ├── processors/            # Event processors
│   │   │   ├── __init__.py
│   │   │   ├── sentiment_processor.py
│   │   │   ├── anomaly_detector.py
│   │   │   ├── rag_indexer.py
│   │   │   ├── red_flag_scanner.py
│   │   │   ├── earnings_processor.py
│   │   │   └── alert_evaluator.py
│   │   │
│   │   ├── ai/                    # AI/ML layer
│   │   │   ├── __init__.py
│   │   │   ├── sentiment_model.py  # FinBERT inference wrapper
│   │   │   ├── llm_client.py      # vLLM client for Llama
│   │   │   ├── rag_engine.py      # RAG pipeline
│   │   │   ├── embeddings.py      # Embedding service
│   │   │   ├── report_generator.py # Research report generation
│   │   │   ├── query_decomposer.py # Complex query breakdown
│   │   │   └── prompts/
│   │   │       ├── research.py
│   │   │       ├── screener.py
│   │   │       ├── summary.py
│   │   │       └── analysis.py
│   │   │
│   │   └── db/                    # Database layer
│   │       ├── __init__.py
│   │       ├── session.py          # Async session factory
│   │       ├── repositories/       # Repository pattern
│   │       │   ├── base.py
│   │       │   ├── company_repo.py
│   │       │   ├── market_repo.py
│   │       │   ├── filing_repo.py
│   │       │   └── user_repo.py
│   │       ├── redis_client.py
│   │       ├── qdrant_client.py
│   │       └── timescale.py
│   │
│   ├── tasks/                     # Celery tasks
│   │   ├── __init__.py
│   │   ├── celery_app.py
│   │   ├── scheduled.py           # Celery Beat schedules
│   │   ├── collection_tasks.py
│   │   ├── analysis_tasks.py
│   │   ├── notification_tasks.py
│   │   └── report_tasks.py
│   │
│   └── tests/                     # Comprehensive tests
│       ├── conftest.py            # Fixtures, test DB, mocks
│       ├── factories/             # Model factories (factory_boy)
│       │   ├── company_factory.py
│       │   ├── user_factory.py
│       │   └── market_factory.py
│       ├── unit/
│       │   ├── test_sentiment_model.py
│       │   ├── test_anomaly_detector.py
│       │   ├── test_red_flag_scanner.py
│       │   ├── test_screener_service.py
│       │   └── test_rag_engine.py
│       ├── integration/
│       │   ├── test_market_api.py
│       │   ├── test_company_api.py
│       │   ├── test_filing_pipeline.py
│       │   └── test_websocket.py
│       └── e2e/
│           ├── test_full_analysis_flow.py
│           └── test_screener_flow.py
│
├── frontend/                      # Next.js 14 frontend
│   ├── Dockerfile
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── next.config.js
│   ├── components.json            # shadcn/ui config
│   │
│   ├── public/
│   │   ├── icons/
│   │   └── images/
│   │
│   ├── src/
│   │   ├── app/                   # App Router pages
│   │   │   ├── layout.tsx         # Root layout (dark mode, fonts)
│   │   │   ├── page.tsx           # Landing page (Aceternity UI)
│   │   │   ├── (auth)/
│   │   │   │   ├── login/page.tsx
│   │   │   │   └── signup/page.tsx
│   │   │   ├── (dashboard)/       # Authenticated layout group
│   │   │   │   ├── layout.tsx     # Dashboard layout (sidebar, navbar)
│   │   │   │   ├── dashboard/page.tsx
│   │   │   │   ├── company/[symbol]/page.tsx
│   │   │   │   ├── screener/page.tsx
│   │   │   │   ├── earnings/page.tsx
│   │   │   │   ├── portfolio/page.tsx
│   │   │   │   ├── chat/page.tsx
│   │   │   │   ├── regulatory/page.tsx
│   │   │   │   └── settings/page.tsx
│   │   │   └── api/               # API routes (BFF pattern)
│   │   │       ├── auth/[...nextauth]/route.ts
│   │   │       └── proxy/[...path]/route.ts
│   │   │
│   │   ├── components/
│   │   │   ├── ui/                # shadcn/ui components
│   │   │   │   ├── button.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── command.tsx    # Cmd+K palette
│   │   │   │   ├── data-table.tsx
│   │   │   │   ├── dialog.tsx
│   │   │   │   ├── sheet.tsx
│   │   │   │   ├── tabs.tsx
│   │   │   │   └── ... (all shadcn components)
│   │   │   │
│   │   │   ├── aceternity/        # Aceternity UI components
│   │   │   │   ├── spotlight.tsx
│   │   │   │   ├── moving-border.tsx
│   │   │   │   ├── text-generate-effect.tsx
│   │   │   │   ├── background-beams.tsx
│   │   │   │   ├── infinite-moving-cards.tsx
│   │   │   │   └── bento-grid.tsx
│   │   │   │
│   │   │   ├── charts/            # Financial chart components
│   │   │   │   ├── price-chart.tsx        # TradingView candlestick
│   │   │   │   ├── sentiment-timeline.tsx # Sentiment over time
│   │   │   │   ├── sector-donut.tsx       # Sector allocation
│   │   │   │   ├── fii-dii-flow.tsx       # Institutional flows
│   │   │   │   ├── financial-bar.tsx      # Revenue/profit bars
│   │   │   │   ├── risk-heatmap.tsx       # Portfolio risk
│   │   │   │   ├── market-treemap.tsx     # Market cap treemap
│   │   │   │   └── sparkline.tsx          # Inline mini charts
│   │   │   │
│   │   │   ├── dashboard/         # Dashboard-specific components
│   │   │   │   ├── market-overview.tsx
│   │   │   │   ├── market-ticker-bar.tsx  # Scrolling ticker
│   │   │   │   ├── ai-market-brief.tsx
│   │   │   │   ├── trending-stocks.tsx
│   │   │   │   ├── recent-alerts.tsx
│   │   │   │   └── portfolio-summary.tsx
│   │   │   │
│   │   │   ├── company/           # Company page components
│   │   │   │   ├── company-header.tsx
│   │   │   │   ├── financial-statements.tsx
│   │   │   │   ├── promoter-analysis.tsx
│   │   │   │   ├── red-flag-card.tsx
│   │   │   │   ├── peer-comparison.tsx
│   │   │   │   ├── news-feed.tsx
│   │   │   │   └── ai-research-panel.tsx
│   │   │   │
│   │   │   ├── screener/          # Screener components
│   │   │   │   ├── natural-language-input.tsx
│   │   │   │   ├── filter-builder.tsx
│   │   │   │   └── results-table.tsx
│   │   │   │
│   │   │   ├── chat/              # Research chat components
│   │   │   │   ├── chat-interface.tsx
│   │   │   │   ├── message-bubble.tsx
│   │   │   │   ├── inline-chart.tsx
│   │   │   │   └── source-citation.tsx
│   │   │   │
│   │   │   └── shared/            # Shared components
│   │   │       ├── sidebar.tsx
│   │   │       ├── navbar.tsx
│   │   │       ├── command-palette.tsx
│   │   │       ├── stock-badge.tsx    # RELIANCE ▲2.3%
│   │   │       ├── loading-skeleton.tsx
│   │   │       └── error-boundary.tsx
│   │   │
│   │   ├── hooks/                 # Custom React hooks
│   │   │   ├── use-market-data.ts     # WebSocket market data
│   │   │   ├── use-company.ts         # Company data fetching
│   │   │   ├── use-screener.ts        # Screener state
│   │   │   ├── use-portfolio.ts       # Portfolio management
│   │   │   ├── use-keyboard.ts        # Keyboard shortcuts
│   │   │   └── use-websocket.ts       # Generic WebSocket hook
│   │   │
│   │   ├── lib/                   # Utilities
│   │   │   ├── api-client.ts      # Type-safe API client
│   │   │   ├── utils.ts           # Utility functions
│   │   │   ├── formatters.ts      # ₹ formatting, Indian numbering
│   │   │   ├── constants.ts       # App constants
│   │   │   └── validators.ts      # Form validation schemas (zod)
│   │   │
│   │   ├── stores/                # Zustand stores
│   │   │   ├── auth-store.ts
│   │   │   ├── market-store.ts
│   │   │   └── ui-store.ts
│   │   │
│   │   └── types/                 # TypeScript types
│   │       ├── api.ts             # API response types
│   │       ├── market.ts
│   │       ├── company.ts
│   │       └── portfolio.ts
│   │
│   ├── __tests__/                 # Frontend tests
│   │   ├── components/
│   │   │   ├── price-chart.test.tsx
│   │   │   ├── red-flag-card.test.tsx
│   │   │   └── screener.test.tsx
│   │   ├── hooks/
│   │   │   └── use-market-data.test.ts
│   │   └── e2e/
│   │       └── dashboard.spec.ts  # Playwright
│   │
│   └── playwright.config.ts
│
├── ml/                            # ML training & evaluation
│   ├── Dockerfile.training        # GPU training container
│   ├── notebooks/
│   │   ├── 01_sentiment_data_prep.ipynb
│   │   ├── 02_finbert_finetuning.ipynb
│   │   ├── 03_sentiment_evaluation.ipynb
│   │   ├── 04_llama_data_prep.ipynb
│   │   ├── 05_llama_finetuning.ipynb
│   │   └── 06_rag_evaluation.ipynb
│   ├── scripts/
│   │   ├── train_sentiment.py
│   │   ├── train_llama.py
│   │   ├── evaluate_sentiment.py
│   │   ├── evaluate_rag.py
│   │   └── export_model.py
│   ├── data/
│   │   ├── raw/
│   │   ├── processed/
│   │   └── evaluation/
│   └── configs/
│       ├── sentiment_config.yaml
│       └── llama_config.yaml
│
├── infra/                         # Infrastructure configs
│   ├── nginx/
│   │   └── nginx.conf
│   ├── postgres/
│   │   └── init.sql               # Initial schema + TimescaleDB setup
│   ├── redis/
│   │   └── redis.conf
│   ├── prometheus/
│   │   └── prometheus.yml
│   └── grafana/
│       └── dashboards/
│           └── finsight.json
│
├── scripts/                       # Utility scripts
│   ├── seed_data.py              # Seed DB with sample data
│   ├── setup_dev.sh              # Dev environment setup
│   ├── run_migrations.sh
│   └── health_check.sh
│
└── docs/                          # Documentation
    ├── API.md                     # API documentation
    ├── CONTRIBUTING.md
    ├── DEPLOYMENT.md
    └── DATA_SOURCES.md
```

---

## 🐳 One-Click Docker Deployment

### docker-compose.yml Strategy

```yaml
# Single command: docker compose up
# Everything starts with proper health checks and dependency ordering:
# 
# 1. PostgreSQL + TimescaleDB (data layer)
# 2. Redis (cache + streams)
# 3. Qdrant (vector store)
# 4. MinIO (object storage)
# 5. Backend API (FastAPI)
# 6. Celery Worker (background tasks)
# 7. Celery Beat (scheduled tasks)
# 8. Frontend (Next.js)
# 9. Nginx (reverse proxy)
#
# Optional (GPU required):
# 10. vLLM (LLM serving)
# 11. Sentiment Model Server
#
# For development:
# - Hot reload on both frontend and backend
# - Debug ports exposed
# - Volume mounts for code
# - pgAdmin for DB inspection
```

### Environment Management

```
.env.example — Complete documentation of every env var:

# ============================================
# 🇮🇳 FinSight India — Environment Variables
# ============================================
# Copy this to .env and fill in your values

# --- Database ---
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=finsight
POSTGRES_USER=finsight
POSTGRES_PASSWORD=changeme_in_production

# --- Redis ---
REDIS_URL=redis://redis:6379/0

# --- Qdrant ---
QDRANT_URL=http://qdrant:6333

# --- API Keys (Indian Market Data) ---
# Get from: https://www.nseindia.com/
NSE_API_ENABLED=true
# No API key needed for NSE (web scraping with proper headers)

# Get from: https://www.alphavantage.co/
ALPHA_VANTAGE_API_KEY=

# Get from: https://newsapi.org/
NEWS_API_KEY=

# --- AI/ML ---
# Set to "mock" for development without GPU
AI_MODE=mock  # Options: mock, local, remote
VLLM_URL=http://vllm:8000
SENTIMENT_MODEL_PATH=models/finbert-indian
LLM_MODEL_PATH=models/llama-3.1-8b-finance

# --- Auth ---
JWT_SECRET_KEY=generate_a_random_secret_here
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=

# --- Feature Flags ---
ENABLE_REAL_TIME_STREAMING=true
ENABLE_SENTIMENT_ANALYSIS=true
ENABLE_LLM_REPORTS=true
ENABLE_ANOMALY_DETECTION=true
```

---

## 🧪 Testing Strategy

### Test Pyramid

```
                    ╱╲
                   ╱  ╲
                  ╱ E2E ╲        — 5-10 critical flows (Playwright)
                 ╱────────╲       
                ╱Integration╲    — API tests, DB tests, pipeline tests
               ╱──────────────╲   
              ╱   Unit Tests    ╲ — Every service, model, utility function
             ╱────────────────────╲

Unit Tests (~200):
  - Every service method
  - Every collector (with mocked HTTP)
  - Sentiment model inference (with sample data)
  - RAG retrieval logic
  - Red flag scanner rules
  - Anomaly detection algorithms
  - Indian number formatting
  - Financial ratio calculations

Integration Tests (~50):
  - API endpoint → Database round-trips
  - Collector → Redis Stream → Processor pipelines
  - RAG query → Qdrant → LLM → Response
  - WebSocket connection and message flow
  - Auth flow (signup → login → protected endpoint)

E2E Tests (~10):
  - User signs up → sees dashboard → searches company → gets analysis
  - User imports portfolio → sees X-ray → gets recommendations
  - Natural language screener → filters applied → results shown
  - Real-time alert → notification → user clicks → sees analysis
```

### Error Handling Philosophy

```python
# NOT THIS (generic, undebuggable):
try:
    result = await fetch_nse_data(symbol)
except Exception as e:
    logger.error(f"Error: {e}")
    raise HTTPException(500, "Something went wrong")

# THIS (structured, debuggable, recoverable):
class FinSightError(Exception):
    """Base exception with structured context"""
    def __init__(self, message: str, code: str, context: dict = None):
        self.message = message
        self.code = code
        self.context = context or {}
        super().__init__(message)

class DataCollectionError(FinSightError):
    """Raised when external data source fails"""
    pass

class NSEDataError(DataCollectionError):
    """NSE-specific data errors"""
    pass

class AnalysisError(FinSightError):
    """Raised when AI analysis fails"""
    pass

# Usage:
async def fetch_nse_data(symbol: str) -> NSEQuote:
    try:
        response = await self.http_client.get(
            f"{NSE_BASE_URL}/api/quote-equity?symbol={symbol}",
            headers=NSE_HEADERS,
            timeout=10.0,
        )
        response.raise_for_status()
        return NSEQuote.model_validate(response.json())
    except httpx.TimeoutException:
        raise NSEDataError(
            message=f"NSE API timeout for {symbol}",
            code="NSE_TIMEOUT",
            context={"symbol": symbol, "timeout": 10.0},
        )
    except httpx.HTTPStatusError as e:
        raise NSEDataError(
            message=f"NSE API returned {e.response.status_code} for {symbol}",
            code="NSE_HTTP_ERROR",
            context={"symbol": symbol, "status": e.response.status_code},
        )
    except ValidationError as e:
        raise NSEDataError(
            message=f"NSE response parsing failed for {symbol}",
            code="NSE_PARSE_ERROR",
            context={"symbol": symbol, "errors": e.errors()},
        )

# Global error handler converts to structured API response:
@app.exception_handler(FinSightError)
async def finsight_error_handler(request: Request, exc: FinSightError):
    logger.error(
        "finsight_error",
        error_code=exc.code,
        message=exc.message,
        context=exc.context,
        path=request.url.path,
    )
    return JSONResponse(
        status_code=error_code_to_status(exc.code),
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
                "request_id": request.state.request_id,
            }
        },
    )
```

### Structured Logging

```python
# Every log line is JSON, searchable, filterable:
import structlog

logger = structlog.get_logger()

# Example log output:
# {
#   "event": "nse_data_fetched",
#   "symbol": "RELIANCE",
#   "price": 2456.75,
#   "latency_ms": 234,
#   "timestamp": "2026-02-28T10:30:00Z",
#   "request_id": "req_abc123",
#   "level": "info"
# }
```

---

## 🚀 Implementation Phases (Detailed Sprint Plan)

### Phase 0: Foundation (Week 1) — "Walking Skeleton"
**Goal:** Docker Compose starts all services, frontend shows a page, API returns data.

```
Tasks:
  □ Initialize monorepo structure
  □ Set up Docker Compose with all services (PG, Redis, Qdrant, MinIO)
  □ Create FastAPI app skeleton with health check endpoint
  □ Set up database models + Alembic migrations
  □ Create Next.js app with shadcn/ui + Aceternity UI installed
  □ Set up Tailwind config with FinSight design tokens (colors, fonts)
  □ Build landing page (Aceternity hero + feature grid + pricing)
  □ Set up structured logging + error handling patterns
  □ Set up pytest + factory_boy + async test fixtures
  □ Set up CI pipeline (GitHub Actions: lint + test)
  □ Makefile with: make dev, make test, make lint, make build
  □ README with setup instructions
```

### Phase 1: Data Layer (Week 2-3) — "The Pipes"
**Goal:** Market data flows into the system, companies are searchable.

```
Tasks:
  □ Build NSE data collector (prices, indices, corporate actions)
  □ Build BSE data collector (corporate filings, announcements)
  □ Build FII/DII flow collector
  □ Build news aggregator (MoneyControl, ET, Mint RSS feeds)
  □ Set up Redis Streams for event processing
  □ Store market data in TimescaleDB with proper partitioning
  □ Build company master database (5000+ listed companies)
  □ Create company profile service (financials, ratios, shareholding)
  □ Build financial statement parser (quarterly results from BSE)
  □ API: GET /market/indices, GET /company/{symbol}/profile
  □ API: GET /company/{symbol}/financials, GET /market/fii-dii
  □ Write unit tests for all collectors (mocked HTTP responses)
  □ Write integration tests for data pipelines
  □ Celery Beat schedules for all collectors
```

### Phase 2: Core Frontend (Week 3-4) — "The Dashboard"
**Goal:** Beautiful, functional dashboard with real data.

```
Tasks:
  □ Dashboard layout (sidebar + top bar + content area)
  □ Market overview widget (Nifty, Sensex, Bank Nifty — live)
  □ Scrolling ticker bar (top gainers/losers)
  □ FII/DII flow chart (daily bars, cumulative line)
  □ Trending stocks component (most active, biggest movers)
  □ Company deep dive page:
      □ Price chart (TradingView Lightweight Charts, candlestick)
      □ Financial statements table (P&L, BS, CF — tabbed, interactive)
      □ Key ratios card grid (PE, ROE, ROCE, Debt/Equity)
      □ Shareholding pattern chart (promoter/FII/DII/public — stacked bar)
      □ Peer comparison table
  □ Search component (Cmd+K command palette, fuzzy search 5000+ companies)
  □ Stock badge component (RELIANCE ▲2.3% green pill)
  □ Indian number formatting (₹1.2L Cr, not $1.2B)
  □ Responsive design (mobile-first for key pages)
  □ Loading skeletons for every data component
  □ Error boundaries with retry buttons
  □ Dark mode polished
```

### Phase 3: Sentiment & Red Flags (Week 5-6) — "The Intelligence"
**Goal:** AI-powered analysis that no other Indian platform offers.

```
Tasks:
  □ Fine-tune FinBERT on Indian financial text corpus
  □ Deploy sentiment model as FastAPI service (or in-process)
  □ Sentiment analysis pipeline for news articles
  □ Sentiment timeline chart (company-level, per-aspect)
  □ RED FLAG SCANNER:
      □ Promoter pledging detector (>20%, >50% thresholds)
      □ Auditor change tracker (flags frequent changes)
      □ Related party transaction analyzer
      □ Debt spike detector (sudden D/E ratio increase)
      □ Cash flow vs profit divergence
      □ Promoter salary vs company size ratio
      □ SEBI/regulatory order scanner
  □ Red flag card component (visual, color-coded severity)
  □ Company red flag score (0-100, aggregated)
  □ Sentiment API endpoints
  □ Red flag API endpoints
  □ Unit tests for every red flag rule
  □ Evaluation: sentiment accuracy on Indian test set
```

### Phase 4: Smart Screener (Week 6-7) — "The Power Tool"
**Goal:** Natural language stock screening that feels magical.

```
Tasks:
  □ Build screener filter engine (200+ financial metrics)
  □ Natural language → filter translation (LLM-powered)
  □ Screener API: POST /screener/query (NL), POST /screener/filter (structured)
  □ Results pagination with virtual scrolling (5000+ rows)
  □ Frontend:
      □ Natural language input with suggestion chips
      □ Visual filter builder (drag-drop, AND/OR logic)
      □ Results data table (TanStack Table, sortable, exportable)
      □ Column customization (choose which metrics to show)
      □ Save & name screens
      □ Share screen via URL
  □ Pre-built screens: "Warren Buffett", "High Growth Midcap", "Dividend Aristocrats India"
  □ Tests for NL → filter parsing
  □ Tests for screener query engine
```

### Phase 5: RAG & Research Chat (Week 7-8) — "The Brain"
**Goal:** Ask any question about Indian markets and get an analyst-quality answer.

```
Tasks:
  □ Build document ingestion pipeline:
      □ Annual report PDF → chunks (with table extraction)
      □ BSE corporate announcements → chunks
      □ News articles → chunks
      □ Earnings call transcripts → chunks
  □ Embed and index in Qdrant with rich metadata
  □ Build time-aware hybrid retrieval (vector + BM25 + recency)
  □ Build query decomposition for multi-company questions
  □ Fine-tune Llama 3.1 8B on Indian financial analysis data
  □ Deploy with vLLM (or use mock mode for CPU-only dev)
  □ Research chat API: POST /research/query (streaming response)
  □ Frontend:
      □ Chat interface (ChatGPT-like, with streaming)
      □ Inline chart rendering in chat responses
      □ Source citations (clickable, with relevant excerpt)
      □ Conversation history (sidebar)
      □ "Analyze this company" quick action
  □ RAG evaluation: NDCG@10 on Indian financial test set
  □ Response quality evaluation (structured rubric)
```

### Phase 6: Real-Time & Alerts (Week 8-9) — "The Pulse"
**Goal:** Live data streaming, anomaly detection, custom alerts.

```
Tasks:
  □ WebSocket server for real-time price streaming
  □ Frontend WebSocket hooks with reconnection logic
  □ Live price updates on dashboard + company pages
  □ Anomaly detection engine:
      □ Price spike detector (Z-score based)
      □ Volume surge detector
      □ Unusual options activity (if data available)
      □ Circuit breaker alerts
      □ Block deal / bulk deal detector
  □ Custom alert rules:
      □ "Alert me when RELIANCE crosses ₹2500"
      □ "Alert me on any red flag for my portfolio companies"
      □ "Alert me on FII selling > ₹5000 Cr"
  □ Push notifications (browser + planned: mobile)
  □ Alert management UI (create, edit, delete, history)
  □ Regulatory pulse feed (SEBI + RBI circulars with AI analysis)
```

### Phase 7: Portfolio & Reports (Week 9-10) — "The Product"
**Goal:** Portfolio X-ray, PDF reports, export functionality.

```
Tasks:
  □ Portfolio import (CSV upload: Zerodha, Groww, AngelOne formats)
  □ Portfolio dashboard:
      □ Holdings table with live P&L
      □ Sector allocation donut chart
      □ Risk heatmap
      □ Promoter quality aggregate score
      □ AI-generated portfolio summary
  □ "What If" scenario engine:
      □ Interest rate change impact
      □ Sector rotation impact
      □ Currency movement impact
  □ Research report PDF generation:
      □ Company analysis report (branded PDF)
      □ Portfolio health report
      □ Screener results export (CSV + PDF)
  □ AI rebalancing suggestions
  □ Historical portfolio performance tracking
```

### Phase 8: Auth, Billing & Polish (Week 10-11) — "The Business"
**Goal:** Production-ready with authentication and payment.

```
Tasks:
  □ Auth system:
      □ Google OAuth (NextAuth.js)
      □ Email/password (with verification)
      □ JWT tokens with refresh
      □ API key management for Pro users
  □ Rate limiting per tier
  □ Razorpay integration for ₹999/₹2,999 subscriptions
  □ Usage tracking (analyses/month)
  □ Settings page (profile, plan, API keys, notification prefs)
  □ Onboarding flow (select sectors, add watchlist, import portfolio)
  □ Performance optimization:
      □ API response caching strategy
      □ Frontend bundle optimization
      □ Image optimization
      □ Database query optimization (EXPLAIN ANALYZE)
  □ Security hardening:
      □ CORS configuration
      □ SQL injection prevention (SQLAlchemy parameterized)
      □ XSS prevention (Next.js built-in)
      □ Rate limiting + IP blocking
      □ API input validation (Pydantic strict mode)
  □ SEO for landing page + public company pages
```

### Phase 9: Polish, Demo & Launch (Week 11-12) — "Ship It"
**Goal:** Demo video, documentation, deployment ready.

```
Tasks:
  □ End-to-end testing of all critical flows
  □ Performance benchmarking (load testing with locust)
  □ Monitoring setup (Prometheus + Grafana dashboards)
  □ Error tracking (Sentry integration)
  □ Production Docker Compose + deployment guide
  □ Demo video: 5-minute walkthrough of all features
  □ Landing page final polish
  □ Documentation: README, API docs, contributing guide
  □ Seed data script (50 popular Indian companies, fully loaded)
  □ One-command deployment: make deploy
```

---

## 📊 Metrics That Prove This Is Production-Grade

| Metric | Target | How We Prove It |
|--------|--------|----------------|
| API response time (p95) | <200ms | Prometheus metrics dashboard |
| Dashboard load time | <1.5s | Lighthouse score >90 |
| Sentiment model accuracy | >85% on Indian text | Evaluation notebook with test set |
| Red flag detection precision | >90% | Backtested against known frauds |
| RAG retrieval NDCG@10 | >0.70 | Evaluation on Indian financial Q&A |
| Test coverage (backend) | >80% | CI badge in README |
| Test coverage (frontend) | >70% | CI badge in README |
| Docker startup time | <2 min | `time docker compose up` |
| Uptime (production) | >99.5% | Grafana uptime dashboard |
| Concurrent users | >1000 | Load test report |

---

## 🎯 What Makes This Portfolio-Worthy

1. **Not a wrapper** — Custom data pipelines, custom models, custom analysis engine
2. **Real data, real value** — Actual NSE/BSE data, actual SEBI filings, actual earnings calls
3. **India-specific IP** — Promoter analysis, FII/DII intelligence, RBI decoder — unique to Indian market
4. **Production engineering** — Docker, CI/CD, monitoring, structured logging, error handling, tests
5. **YC-quality frontend** — Aceternity UI landing, shadcn dashboard, TradingView charts
6. **Measurable AI** — Sentiment accuracy benchmarks, RAG evaluation, not just "it uses GPT"
7. **Business model** — Clear pricing, TAM analysis, competitive positioning
8. **One-click deploy** — `docker compose up` and everything works

---

## 🔑 Indian Market API Cheat Sheet

```python
# NSE India (No API key needed, but needs proper headers)
# Rate limit: ~3 req/sec, use session cookies
NSE_BASE = "https://www.nseindia.com"
NSE_API = "https://www.nseindia.com/api"
# /api/quote-equity?symbol=RELIANCE — Quote
# /api/historical/cm/equity?symbol=RELIANCE — Historical
# /api/corporateActions?index=equities — Corporate actions
# /api/filedInformation/corporateFiling?symbol=RELIANCE — Filings
# /api/equity-stockIndices?index=NIFTY 50 — Index constituents

# BSE India
BSE_BASE = "https://api.bseindia.com/BseIndiaAPI/api"
# /getScripHeaderData/Equity/{bse_code} — Company header
# /AnnGetData/w — Corporate announcements
# /Abordhist/w — Board meeting results

# Alpha Vantage (for backup + additional data)
# Free tier: 5 API calls/min

# MoneyControl (RSS for news, scraping for data)
MC_RSS = "https://www.moneycontrol.com/rss/"

# RBI
RBI_BASE = "https://www.rbi.org.in/scripts"
# Monetary policy PDFs, weekly statistical supplement

# SEBI
SEBI_BASE = "https://www.sebi.gov.in"
# Adjudication orders, settlement orders, circulars
```

---

*This is not a tutorial project. This is a startup.*
