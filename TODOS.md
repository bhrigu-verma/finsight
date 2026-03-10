# FinSight India — Master Implementation Checklist

> Every task below is atomic, testable, and has clear acceptance criteria.
> Work through phases sequentially. Tasks within a phase can be parallelized.
> Mark with [x] when complete. Add PR links.

---

## Phase 0: Foundation — "Walking Skeleton" (Week 1)

### 0.1 Monorepo Setup
- [ ] Create root `package.json` (if needed for monorepo tooling)
- [ ] Create `Makefile` with targets: `dev`, `test`, `lint`, `build`, `deploy`, `seed`, `migrate`
- [ ] Create `.env.example` with ALL environment variables documented
- [ ] Create `.gitignore` (Python, Node, Docker, IDE, .env, models/)
- [ ] Create `README.md` with: project overview, screenshots placeholder, setup instructions

### 0.2 Docker Infrastructure
- [ ] Create root `docker-compose.yml`:
  - [ ] PostgreSQL 16 + TimescaleDB extension (port 5432)
  - [ ] Redis 7 (port 6379)
  - [ ] Qdrant (port 6333)
  - [ ] MinIO (port 9000, console 9001)
  - [ ] Health checks on all services
  - [ ] Named volumes for data persistence
  - [ ] Internal network for service communication
- [ ] Create `docker-compose.dev.yml` (override for hot reload, debug ports, pgAdmin)
- [ ] Create `docker-compose.prod.yml` (override for production settings)
- [ ] Verify: `docker compose up` starts all infra services within 60 seconds

### 0.3 Backend Skeleton
- [ ] Create `backend/Dockerfile` (Python 3.12 slim, multi-stage build)
- [ ] Create `backend/pyproject.toml` with Poetry dependencies:
  - fastapi, uvicorn, pydantic, pydantic-settings
  - sqlalchemy[asyncio], asyncpg, alembic
  - redis, httpx, celery
  - structlog, python-json-logger
  - pytest, pytest-asyncio, factory-boy, httpx (test)
  - ruff, mypy (dev)
- [ ] Create `backend/app/main.py` — FastAPI app factory with:
  - CORS middleware (configurable origins)
  - Request ID middleware
  - Structured logging middleware
  - Global exception handler
  - `/health` endpoint returning service status
  - `/ready` endpoint checking DB + Redis connectivity
- [ ] Create `backend/app/config.py` — Pydantic Settings class:
  - Database URL, Redis URL, Qdrant URL
  - API keys (NSE, news, etc.)
  - AI mode (mock/local/remote)
  - Feature flags
  - Log level
  - All from environment variables
- [ ] Create `backend/app/core/exceptions.py` — Exception hierarchy:
  - `FinSightError` (base)
  - `DataCollectionError`, `NSEDataError`, `BSEDataError`
  - `AnalysisError`, `SentimentError`, `RAGError`
  - `AuthenticationError`, `AuthorizationError`
  - `RateLimitError`, `ValidationError`
  - Each with: message, code, context dict
- [ ] Create `backend/app/core/logging.py` — Structlog configuration
- [ ] Create `backend/app/core/events.py` — Startup/shutdown event handlers
- [ ] Create `backend/app/dependencies.py` — FastAPI dependency injection
- [ ] Verify: `docker compose up backend` starts, `/health` returns 200

### 0.4 Database Foundation
- [ ] Create `backend/app/models/base.py` — Base SQLAlchemy model:
  - `id` (UUID primary key)
  - `created_at`, `updated_at` (with timezone)
  - `__tablename__` auto-generation
- [ ] Create `backend/app/db/session.py` — Async session factory
- [ ] Create initial Alembic setup (`alembic init`, configure for async)
- [ ] Create `infra/postgres/init.sql`:
  - Enable TimescaleDB extension
  - Enable pgcrypto extension
  - Create initial schemas
- [ ] Create first migration: users table
  - id, email, name, hashed_password, google_id
  - subscription_tier (free/pro/premium/institutional)
  - created_at, updated_at
- [ ] Verify: migrations run on docker compose up

### 0.5 Frontend Skeleton
- [ ] Create Next.js 14 app: `npx create-next-app@latest frontend --typescript --tailwind --app --src-dir`
- [ ] Install shadcn/ui: `npx shadcn-ui@latest init`
- [ ] Install initial shadcn components: button, card, command, dialog, dropdown-menu, input, sheet, tabs, badge, separator, skeleton, tooltip, avatar, scroll-area
- [ ] Install Aceternity UI dependencies: framer-motion, clsx, tailwind-merge
- [ ] Copy Aceternity UI components: spotlight, background-beams, text-generate-effect, moving-border, bento-grid, infinite-moving-cards
- [ ] Install chart libraries: lightweight-charts, recharts, @tremor/react
- [ ] Install state management: @tanstack/react-query, zustand
- [ ] Configure Tailwind: dark mode class strategy, custom colors (finance green/red), custom fonts (Inter + JetBrains Mono for numbers)
- [ ] Create `frontend/Dockerfile` (multi-stage: deps → build → runner)
- [ ] Create `frontend/src/lib/api-client.ts` — Typed fetch wrapper with error handling
- [ ] Create `frontend/src/lib/formatters.ts`:
  - `formatINR(amount)` → "₹1,23,456" (Indian numbering system)
  - `formatCrores(amount)` → "₹1.2L Cr"
  - `formatPercent(value)` → "+2.34%"
  - `formatLargeNumber(n)` → "1.2K", "45.6L", "12.3Cr"
- [ ] Verify: `docker compose up frontend` serves on port 3000

### 0.6 Landing Page
- [ ] Build hero section:
  - Aceternity Spotlight effect background
  - Headline: "The Bloomberg Terminal India Deserves" (TextGenerateEffect)
  - Subtext: "AI-powered financial intelligence for every Indian investor"
  - CTA buttons: "Start Free" + "Watch Demo"
  - Live demo widget: type company name → instant mini-analysis
- [ ] Build features section (BentoGrid):
  - Red Flag Scanner
  - Concall in 60 Seconds
  - Smart Screener
  - Portfolio X-Ray
  - AI Research Chat
  - Regulatory Pulse
- [ ] Build social proof section (InfiniteMovingCards):
  - User testimonials (placeholder)
  - "10,000+ analyses generated" counter
  - "Trusted by X investors" counter
- [ ] Build pricing section:
  - 3 tier cards (Free, Pro ₹999/mo, Premium ₹2,999/mo)
  - Feature comparison table
  - "Start Free" CTA on each
- [ ] Build footer:
  - "Built in India 🇮🇳" badge
  - Links: About, Blog, API Docs, Privacy, Terms
  - Social links
- [ ] Mobile responsive (test on 375px, 768px, 1024px, 1440px)

### 0.7 CI/CD Setup
- [ ] Create `.github/workflows/ci.yml`:
  - On PR: lint (ruff + mypy) → test (pytest) → build check
  - Backend tests with Docker Compose services
  - Frontend: lint → type-check → build
- [ ] Create `.github/workflows/cd.yml`:
  - On merge to main: build images → push to registry → deploy
- [ ] Pre-commit hooks: ruff format, ruff check, mypy

### 0.8 Testing Foundation
- [ ] Create `backend/tests/conftest.py`:
  - Async test database (separate from dev DB)
  - Redis mock / test instance
  - FastAPI test client
  - Authentication helpers
  - Factory boy base setup
- [ ] Create `backend/tests/factories/` with UserFactory
- [ ] Create first test: `test_health_endpoint.py`
- [ ] Create frontend test setup: Jest + React Testing Library
- [ ] Verify: `make test` runs all tests green

---

## Phase 1: Data Layer — "The Pipes" (Week 2-3)

### 1.1 Company Master Data
- [ ] Create `company` model:
  - symbol (NSE), bse_code, isin, cin
  - name, industry, sector, sub_sector
  - market_cap_category (large/mid/small/micro)
  - listing_date, face_value
  - is_active, is_index_nifty50, is_index_nifty500
- [ ] Create migration for company table
- [ ] Create company repository (CRUD operations)
- [ ] Build company master data seeder script:
  - Fetch all NSE-listed companies
  - Populate sector, industry, market cap category
  - Should seed ~5000+ companies
- [ ] Create company API: GET /api/v1/companies (with search, filter, pagination)
- [ ] Create company API: GET /api/v1/companies/{symbol}
- [ ] Tests: company CRUD, search, filtering

### 1.2 Market Data Collector
- [ ] Create `backend/app/collectors/base.py`:
  - BaseCollector with retry logic (exponential backoff)
  - HTTP client with proper headers, cookies, timeouts
  - Rate limiter (per-source configurable)
  - Circuit breaker pattern (after N failures, pause collection)
  - Structured logging for every collection run
- [ ] Create `backend/app/collectors/nse_collector.py`:
  - `fetch_quote(symbol)` → current price, volume, OHLC
  - `fetch_index(index_name)` → Nifty 50, Bank Nifty, etc.
  - `fetch_market_status()` → open/closed/pre-market
  - `fetch_top_gainers_losers()` → daily movers
  - `fetch_advances_declines()` → market breadth
  - Handle NSE cookie/session management (NSE blocks without proper cookies)
  - Tests: mock HTTP responses, test parsing, test retry logic
- [ ] Create `backend/app/collectors/bse_collector.py`:
  - `fetch_corporate_announcements(from_date, to_date)`
  - `fetch_board_meeting_results()`
  - `fetch_shareholding_pattern(symbol)`
  - Tests: mock HTTP responses, test parsing
- [ ] Create `backend/app/collectors/fii_dii_collector.py`:
  - `fetch_daily_fii_dii_data()` → buy/sell values for FII and DII
  - `fetch_fii_dii_historical(days=90)`
  - Store in TimescaleDB
  - Tests: parsing, storage
- [ ] Create `market_data` TimescaleDB hypertable:
  - symbol, open, high, low, close, volume, timestamp
  - Create continuous aggregate for daily OHLCV
  - Compression policy for data older than 30 days
- [ ] Create market data repository
- [ ] Create Celery tasks for scheduled collection:
  - Market prices: every 30s during market hours (9:15 AM - 3:30 PM IST)
  - Index data: every 1 min
  - FII/DII: daily at 6 PM IST
  - Market status: every 5 min

### 1.3 Financial Statements
- [ ] Create `financial_statement` model:
  - company_id, period (Q1/Q2/Q3/Q4/Annual), fiscal_year
  - statement_type (P&L / Balance Sheet / Cash Flow)
  - JSON data field for flexible financial data
  - Key denormalized fields: revenue, net_profit, eps, roe, roce, debt_to_equity
- [ ] Create migration
- [ ] Build BSE quarterly results parser:
  - Parse board meeting outcome announcements
  - Extract: revenue, EBITDA, PAT, EPS for quarterly results
  - Handle different formats (standalone vs consolidated)
- [ ] Build financial ratio calculator:
  - PE, PB, EV/EBITDA, ROE, ROCE, Debt/Equity
  - Revenue growth (YoY, QoQ), PAT growth
  - OPM, NPM, Current ratio
  - All with proper null handling for missing data
- [ ] API: GET /api/v1/companies/{symbol}/financials?periods=12
- [ ] API: GET /api/v1/companies/{symbol}/ratios
- [ ] Tests: ratio calculation accuracy, edge cases (negative equity, zero revenue)

### 1.4 Shareholding Data
- [ ] Create `shareholding` model:
  - company_id, quarter, year
  - promoter_holding, promoter_pledge_pct
  - fii_holding, dii_holding, public_holding
  - number_of_shareholders
- [ ] Build BSE shareholding pattern scraper
- [ ] API: GET /api/v1/companies/{symbol}/shareholding?quarters=8
- [ ] Tests: parsing, trend calculation

### 1.5 News Aggregation
- [ ] Create `news_article` model:
  - title, content, summary, source, url
  - published_at, collected_at
  - related_companies (many-to-many)
  - sentiment_score, sentiment_label (nullable, filled later)
- [ ] Build news collector:
  - MoneyControl RSS feeds
  - Economic Times RSS
  - LiveMint RSS
  - Deduplicate by title similarity
  - Extract mentioned company symbols from text
- [ ] Redis Stream: publish new articles to `news.article` channel
- [ ] API: GET /api/v1/companies/{symbol}/news?limit=20
- [ ] API: GET /api/v1/news/trending
- [ ] Tests: RSS parsing, deduplication, company extraction

### 1.6 Redis Streams Setup
- [ ] Create Redis Streams client wrapper:
  - `publish(channel, event)` with serialization
  - `subscribe(channel, consumer_group)` with acknowledgement
  - `create_consumer_group()` setup
  - Dead letter queue for failed events
- [ ] Create event schemas (Pydantic models):
  - `PriceUpdateEvent`
  - `CorporateAnnouncementEvent`
  - `NewsArticleEvent`
  - `FIIDIIFlowEvent`
  - `AnalysisTriggerEvent`
- [ ] Tests: publish/subscribe round-trip, serialization

---

## Phase 2: Core Frontend — "The Dashboard" (Week 3-4)

### 2.1 App Shell
- [ ] Dashboard layout component:
  - Collapsible sidebar (icons when collapsed)
  - Top navigation bar with search + user menu
  - Breadcrumb navigation
  - Footer with status indicators
- [ ] Sidebar navigation items:
  - Dashboard (home icon)
  - Screener (filter icon)
  - Earnings (calendar icon)
  - Portfolio (briefcase icon)
  - Research Chat (message icon)
  - Regulatory (shield icon)
  - Settings (gear icon)
- [ ] Command palette (Cmd+K):
  - Search companies (fuzzy match)
  - Quick actions: "Analyze [company]", "Compare [A] vs [B]"
  - Navigate to any page
  - Keyboard navigation
- [ ] Auth guard: redirect to login if not authenticated
- [ ] Loading states: full-page skeleton for route transitions

### 2.2 Dashboard Page
- [ ] Market overview cards row:
  - NIFTY 50, SENSEX, BANK NIFTY, INDIA VIX
  - Current value, change, % change
  - Mini sparkline (intraday)
  - Green/red color coding
- [ ] Market ticker bar (horizontal scroll):
  - Top 10 gainers + top 10 losers
  - Auto-scrolling marquee effect
  - Click to navigate to company page
- [ ] FII/DII flow widget:
  - Today's FII buy/sell, DII buy/sell
  - 30-day trend bar chart (Recharts)
  - Net flow indicator
- [ ] Trending stocks widget:
  - Most analyzed companies today
  - Biggest volume surges
  - Recent corporate announcements
- [ ] AI Market Brief widget:
  - Auto-generated daily market summary
  - Key events, movers, sector performance
  - "Generated at 9:30 AM IST" timestamp
- [ ] Recent alerts widget:
  - Latest alerts from user's watchlist
  - Red flags detected
  - Price alerts triggered

### 2.3 Company Deep Dive Page
- [ ] Company header component:
  - Company name, symbol, sector, industry
  - Current price (large), change, % change
  - Market cap, 52-week high/low
  - Quick action buttons: "Add to Watchlist", "Analyze", "Compare"
- [ ] Price chart (TradingView Lightweight Charts):
  - Candlestick chart with volume
  - Time range selector: 1D, 1W, 1M, 3M, 6M, 1Y, 5Y, MAX
  - Overlay: 20/50/200 DMA toggles
  - Responsive, touch-friendly
- [ ] Financial statements tabs:
  - Profit & Loss (quarterly + annual toggle)
  - Balance Sheet
  - Cash Flow
  - Interactive table with YoY growth highlighting
  - Export to CSV button
- [ ] Key metrics card grid:
  - Market Cap, PE, PB, EV/EBITDA
  - ROE, ROCE, Debt/Equity
  - Revenue Growth, PAT Growth
  - Dividend Yield
  - Each with sector average comparison
- [ ] Shareholding pattern chart:
  - Stacked bar chart (promoter / FII / DII / public)
  - Quarterly trend (last 8 quarters)
  - Promoter pledge percentage highlighted in red if >20%
- [ ] Peer comparison table:
  - Auto-detect peers by sector
  - Columns: CMP, Market Cap, PE, ROE, Revenue Growth, PAT Growth
  - Sortable, highlighting best/worst in each column
- [ ] News feed:
  - Recent news articles related to company
  - Sentiment badge on each article
  - "Load more" pagination
- [ ] AI Research panel (placeholder for Phase 5):
  - "Generate AI Research Report" button
  - Skeleton placeholder for report content

### 2.4 Shared Components
- [ ] `StockBadge` — "RELIANCE ▲2.3%" green pill
- [ ] `MetricCard` — Label, value, change, sparkline
- [ ] `SentimentBadge` — Bullish/Bearish/Neutral with color
- [ ] `RedFlagBadge` — 🚩 with severity color
- [ ] `LoadingSkeleton` — Configurable skeleton for any component
- [ ] `ErrorBoundary` — Catch errors, show retry button, report to Sentry
- [ ] `EmptyState` — Illustration + message for no data
- [ ] `DataTable` — TanStack Table wrapper with sorting, filtering, pagination
- [ ] `PageHeader` — Title, description, action buttons
- [ ] `Tooltip` — Financial term explanations (hover over "PE Ratio" → explanation)

### 2.5 API Integration
- [ ] Set up TanStack Query provider with defaults:
  - Stale time: 30s for market data, 5min for analysis
  - Error retry: 3 times with exponential backoff
  - Refetch on window focus for market data
- [ ] Create API hooks:
  - `useMarketOverview()` — indices, market status
  - `useCompanyProfile(symbol)` — company details
  - `useCompanyFinancials(symbol)` — financial statements
  - `useCompanyShareholding(symbol)` — shareholding data
  - `useCompanyNews(symbol)` — news articles
  - `useFIIDIIData()` — institutional flows
  - `useCompanySearch(query)` — fuzzy company search
- [ ] Error handling in API client:
  - Network errors → "Connection lost, retrying..."
  - 401 → redirect to login
  - 429 → "Rate limited, please wait"
  - 500 → "Something went wrong, we're looking into it"
  - Custom error toast notifications

---

## Phase 3: Sentiment & Red Flags — "The Intelligence" (Week 5-6)

### 3.1 Sentiment Model
- [ ] Create `ml/data/` directory structure
- [ ] Collect Indian financial news headlines dataset:
  - MoneyControl headlines (scrape archive)
  - Economic Times headlines
  - Label using stock price reaction as proxy (next-day return)
  - Target: 50K+ labeled sentences
- [ ] Fine-tune FinBERT on Indian corpus:
  - Training notebook: `ml/notebooks/01_sentiment_data_prep.ipynb`
  - Training script: `ml/scripts/train_sentiment.py`
  - Config: `ml/configs/sentiment_config.yaml`
  - Evaluate: accuracy, F1, confusion matrix
- [ ] Create sentiment inference service:
  - `backend/app/ai/sentiment_model.py`
  - Load model on startup (or lazy-load)
  - Batch inference for efficiency
  - Mock mode for development without GPU
  - <10ms per prediction target
- [ ] Create sentiment API:
  - POST /api/v1/sentiment/analyze (custom text)
  - GET /api/v1/companies/{symbol}/sentiment/timeline
  - GET /api/v1/companies/{symbol}/sentiment/breakdown
- [ ] Tests: model inference, API endpoints, mock mode

### 3.2 Red Flag Scanner
- [ ] Create `backend/app/processors/red_flag_scanner.py`:
  - `PromoterPledgeFlag`: Alert if pledge >20%, critical if >50%
  - `AuditorChangeFlag`: Alert if auditor changed, critical if >2 times in 5 years
  - `RelatedPartyFlag`: Alert if RPT >10% of revenue, critical if >20%
  - `DebtSpikeFlag`: Alert if D/E increased >50% YoY
  - `CashFlowDivergenceFlag`: PAT growing but operating CF declining
  - `PromoterSalaryFlag`: Promoter compensation >5% of PAT
  - `SEBIOrderFlag`: Any SEBI enforcement action in last 2 years
  - `PromoterStakeDeclineFlag`: Continuous decline for 3+ quarters
- [ ] Each flag returns:
  ```python
  RedFlag(
      type="PROMOTER_PLEDGE",
      severity="HIGH",  # LOW, MEDIUM, HIGH, CRITICAL
      title="Promoter pledging at 45%",
      description="Promoter has pledged 45% of holdings...",
      data={"pledge_pct": 45.2, "threshold": 20},
      recommendation="Monitor closely. High pledge = margin call risk."
  )
  ```
- [ ] Create company risk score (0-100) aggregating all red flags
- [ ] Create red flag API:
  - GET /api/v1/companies/{symbol}/red-flags
  - GET /api/v1/companies/{symbol}/risk-score
- [ ] Frontend: Red flag card component:
  - Color-coded severity (green/yellow/orange/red)
  - Expandable details
  - Historical trend (was this flag present last quarter?)
- [ ] Frontend: Risk score gauge component
- [ ] Tests: EVERY red flag rule with known positive and negative cases
  - Test PromoterPledgeFlag with 0%, 15%, 25%, 55% pledge
  - Test AuditorChangeFlag with 0, 1, 2, 3 changes
  - Test all edge cases (missing data, null values)

### 3.3 Sentiment Timeline
- [ ] Run sentiment on all collected news articles (batch job)
- [ ] Store sentiment results linked to company + date
- [ ] Create sentiment timeline chart component (Recharts):
  - X-axis: time, Y-axis: sentiment score
  - Area chart with green (bullish) / red (bearish)
  - Overlay company events (earnings, filings)
  - Clickable points → show source article
- [ ] Aggregate sentiment: daily average, 7-day moving average
- [ ] Company page integration: add sentiment tab/section

---

## Phase 4: Smart Screener — "The Power Tool" (Week 6-7)

### 4.1 Screener Engine
- [ ] Create screener filter definitions:
  ```
  Filters available:
    Market Cap (range, or category: large/mid/small)
    PE Ratio (range)
    PB Ratio (range)
    ROE (range)
    ROCE (range)
    Debt to Equity (range)
    Revenue Growth YoY (range)
    PAT Growth YoY (range)
    Dividend Yield (range)
    Promoter Holding (range)
    Promoter Pledge (range)
    FII Holding Change (range)
    52-week High/Low proximity (range)
    Sector (multi-select)
    Industry (multi-select)
    Index membership (Nifty 50, Nifty 500, etc.)
    Market Cap (range in Cr)
    Current Price (range)
    Volume (range)
  ```
- [ ] Create screener service with query builder:
  - Accept filter array → build SQLAlchemy query
  - Sorting by any metric
  - Pagination (offset + limit)
  - Returns: list of companies with requested metrics
- [ ] Natural language screener:
  - POST /api/v1/screener/nl with text query
  - LLM translates to structured filters
  - Return both filters applied AND results
  - Example: "IT companies with ROE > 20% and low debt" → filters
- [ ] Pre-built screens (saved as templates):
  - "High Quality Large Caps" — Nifty 50, ROE>15%, D/E<1
  - "Growth Midcaps" — Market cap 5K-50K Cr, Revenue growth >20%
  - "Dividend Aristocrats" — Dividend yield >2%, 5yr consistent payouts
  - "Deep Value" — PE < industry avg, PB < 1.5, positive FCF
  - "Momentum" — Within 10% of 52-week high, volume surge
- [ ] API: POST /api/v1/screener/filter (structured)
- [ ] API: POST /api/v1/screener/nl (natural language)
- [ ] API: GET /api/v1/screener/presets
- [ ] Tests: filter engine accuracy, NL parsing, edge cases

### 4.2 Screener Frontend
- [ ] Natural language input component:
  - Large text input with placeholder examples
  - Suggestion chips below: "High ROE IT companies", "Undervalued midcaps"
  - Submit → show loading → show filters applied + results
- [ ] Visual filter builder:
  - Dropdown to add filter
  - Range slider / number input for each filter
  - AND/OR logic toggle
  - Remove filter button
  - "Apply Filters" button
- [ ] Results table (TanStack Table):
  - Virtual scrolling for 5000+ rows
  - Column selector (choose which metrics)
  - Sort by any column
  - Click row → navigate to company page
  - Export CSV button
  - Infinite scroll or pagination
- [ ] Save screen dialog:
  - Name the screen
  - Save to user's profile
  - Share via URL
- [ ] Mobile responsive screener

---

## Phase 5: RAG & Research Chat — "The Brain" (Week 7-8)

### 5.1 Document Ingestion
- [ ] PDF parser for annual reports:
  - Extract text with layout preservation
  - Extract tables (tabula-py or camelot)
  - Section detection (Director's Report, MD&A, Notes to Accounts)
  - Handle Hindi text in reports
- [ ] BSE announcement text extractor
- [ ] News article full-text extractor
- [ ] Chunking strategy:
  - Financial documents: chunk by section, then by paragraph
  - Tables: keep as single chunk with context
  - Max chunk size: 1000 tokens
  - Overlap: 100 tokens
  - Metadata per chunk: company, document_type, section, date, page
- [ ] Embedding pipeline:
  - Model: sentence-transformers/all-MiniLM-L6-v2 (or Indian finance-specific)
  - Batch embedding with progress tracking
  - Store in Qdrant with metadata payload
- [ ] Qdrant collection setup:
  - Collection: `financial_documents`
  - Payload indices on: company_symbol, document_type, date
  - HNSW index for vector search

### 5.2 RAG Engine
- [ ] Create `backend/app/ai/rag_engine.py`:
  - `retrieve(query, filters, top_k)`:
    - Vector search in Qdrant
    - BM25 search (using Qdrant's built-in or separate index)
    - Reciprocal Rank Fusion to combine
    - Time-aware reranking (recency boost)
    - Metadata filtering (company, date range, document type)
  - `generate(query, context_docs, system_prompt)`:
    - Assemble context with source metadata
    - Call LLM (vLLM or mock)
    - Stream response tokens
    - Return answer + source citations
- [ ] Query decomposition:
  - Complex query → sub-queries
  - "Compare INFY vs TCS revenue growth" → 2 sub-queries
  - Merge results before generation
- [ ] Context assembly:
  - Group by company/topic
  - Add structured data (latest financials) as context
  - Respect token limits (truncate least relevant)
- [ ] Tests: retrieval accuracy, context assembly, response quality

### 5.3 LLM Service
- [ ] Create `backend/app/ai/llm_client.py`:
  - Abstract base: `LLMClient`
  - `VLLMClient` — calls vLLM server
  - `MockLLMClient` — returns template responses for dev
  - `OpenAIClient` — fallback to OpenAI API (optional)
  - Streaming support (SSE)
  - Timeout handling, retry logic
  - Token counting and limit enforcement
- [ ] Fine-tune Llama 3.1 8B (if GPU available):
  - Training data prep notebook
  - QLoRA training script
  - Evaluation script
  - Model export and serving setup
- [ ] vLLM Docker service in docker-compose:
  - GPU passthrough (nvidia runtime)
  - Model volume mount
  - Health check endpoint

### 5.4 Research Chat Frontend
- [ ] Chat interface layout:
  - Sidebar: conversation history list
  - Main area: message thread
  - Bottom: input bar with send button
  - Responsive (mobile: sidebar becomes sheet)
- [ ] Message components:
  - User message bubble
  - AI message bubble with:
    - Markdown rendering
    - Inline tables
    - Inline charts (when response contains data)
    - Source citations (collapsible, with document preview)
    - "Copy" button
    - "Export as PDF" button
- [ ] Streaming response:
  - SSE connection
  - Token-by-token rendering
  - "Stop generating" button
  - Loading indicator
- [ ] Quick actions:
  - "Analyze {company}" button
  - "Compare {A} vs {B}" template
  - "Summarize latest filing" template
  - Recent companies as suggestion chips
- [ ] Conversation management:
  - New conversation
  - Rename conversation
  - Delete conversation
  - Search conversations
- [ ] Tests: chat rendering, streaming, error states

---

## Phase 6: Real-Time & Alerts — "The Pulse" (Week 8-9)

### 6.1 WebSocket Server
- [ ] Create WebSocket manager:
  - Connection management (connect, disconnect, reconnect)
  - Room-based subscriptions (subscribe to specific tickers)
  - Heartbeat/ping-pong for connection health
  - Authentication (JWT token in connection params)
  - Rate limiting per connection
- [ ] Create WebSocket endpoint: /ws/market/{tickers}
  - Stream price updates for subscribed tickers
  - Stream market status changes
  - Stream index updates
- [ ] Create WebSocket endpoint: /ws/alerts
  - Stream personal alerts
  - Stream anomaly notifications
  - Stream analysis completion notifications
- [ ] Frontend WebSocket hook:
  - `useWebSocket(url, options)`:
    - Auto-reconnect with backoff
    - Connection state management
    - Message parsing and routing
    - Unsubscribe on unmount

### 6.2 Anomaly Detection
- [ ] Create `backend/app/processors/anomaly_detector.py`:
  - `PriceSpikeDetector`: Z-score > 3 on 5-min price change
  - `VolumeSurgeDetector`: Volume > 3x 20-day average
  - `CircuitBreakerDetector`: Price hits exchange circuit limits
  - `BlockDealDetector`: Block deal reported by exchange
  - `GapDetector`: Opening price gap > 3% from previous close
- [ ] Each anomaly returns:
  ```python
  Anomaly(
      type="VOLUME_SURGE",
      ticker="RELIANCE",
      severity="MEDIUM",
      title="RELIANCE volume 5x above average",
      data={"current_volume": 5000000, "avg_volume": 1000000},
      timestamp=datetime.now()
  )
  ```
- [ ] Publish anomalies to Redis Stream
- [ ] Store anomaly history in database
- [ ] API: GET /api/v1/anomalies/recent
- [ ] API: GET /api/v1/companies/{symbol}/anomalies
- [ ] Tests: each detector with simulated data

### 6.3 Alert System
- [ ] Create `alert_rule` model:
  - user_id, name, type, conditions (JSON)
  - channels (in_app, email, push)
  - is_active, triggered_count
  - cooldown_minutes (don't re-trigger for X minutes)
- [ ] Alert rule types:
  - Price above/below threshold
  - % change exceeds threshold
  - Red flag detected for watchlist company
  - New filing/announcement for watchlist company
  - FII/DII flow exceeds threshold
  - Custom sentiment threshold
- [ ] Alert evaluator:
  - Subscribe to all relevant Redis Streams
  - For each event, check all matching alert rules
  - Deduplicate (cooldown enforcement)
  - Send via configured channels
- [ ] API: CRUD for alert rules
- [ ] Frontend: alert management page
  - Create alert dialog with condition builder
  - Alert history with timestamps
  - Toggle active/inactive
  - Delete confirmation

---

## Phase 7: Portfolio & Reports — "The Product" (Week 9-10)

### 7.1 Portfolio Management
- [ ] Create `portfolio` and `portfolio_holding` models:
  - portfolio: user_id, name, created_at
  - holding: portfolio_id, symbol, quantity, avg_buy_price, buy_date
- [ ] CSV import service:
  - Parse Zerodha tradebook format
  - Parse Groww portfolio export format
  - Parse AngelOne portfolio export format
  - Auto-detect format
  - Validate symbols against company master
  - Handle partial imports (skip invalid rows, report errors)
- [ ] Portfolio analytics service:
  - Current value (live prices × quantities)
  - Total P&L, P&L per holding
  - Day change
  - Sector allocation (pie chart data)
  - Market cap allocation (large/mid/small split)
  - Concentration risk (any single holding >20% of portfolio?)
  - Promoter quality score (average of holdings)
- [ ] API: CRUD for portfolios and holdings
- [ ] API: GET /api/v1/portfolio/{id}/analytics
- [ ] API: POST /api/v1/portfolio/import (CSV upload)

### 7.2 Portfolio Frontend
- [ ] Portfolio dashboard:
  - Summary cards: Total value, Day P&L, Total P&L, XIRR
  - Holdings table with live prices and P&L
  - Sector allocation donut chart (Recharts)
  - Market cap allocation bar chart
  - Top gainers/losers in portfolio
- [ ] Import flow:
  - Upload CSV dialog
  - Format auto-detection
  - Preview parsed holdings
  - Confirm import
  - Error report for failed rows
- [ ] Portfolio X-Ray:
  - Risk heatmap: each holding as colored cell
  - Promoter quality aggregate score
  - "Weakest links" — holdings with most red flags
  - Sector comparison vs Nifty 50
- [ ] "What If" scenario cards:
  - "If RBI raises rates 50bps" → estimated portfolio impact
  - "If INR depreciates 5%" → impact on IT vs domestic holdings
  - "If crude oil rises 20%" → impact analysis

### 7.3 Report Generation
- [ ] Research report service:
  - Input: company symbol + analysis type
  - Output: structured report (JSON) + PDF
  - Sections: Executive Summary, Financial Highlights, Bull/Bear Case, Key Risks, Valuation, Peer Comparison
  - Uses fine-tuned LLM + RAG for content
  - Uses financial data for tables and charts
- [ ] PDF generation:
  - Use weasyprint or reportlab
  - Branded template (FinSight header, footer with disclaimer)
  - Embedded charts (matplotlib → PNG → PDF)
  - Table formatting
- [ ] API: POST /api/v1/research/generate-report
- [ ] API: GET /api/v1/research/reports/{id} (status)
- [ ] API: GET /api/v1/research/reports/{id}/download (PDF)
- [ ] Frontend: "Generate Report" button → progress indicator → download
- [ ] Screener results export: CSV download

---

## Phase 8: Auth, Billing & Polish — "The Business" (Week 10-11)

### 8.1 Authentication
- [ ] NextAuth.js setup:
  - Google OAuth provider
  - Credentials provider (email/password)
  - JWT strategy
  - Session management
- [ ] Backend auth:
  - JWT verification middleware
  - User creation on first login
  - API key generation for Pro users
  - Refresh token rotation
- [ ] Auth pages:
  - Login page (Google button + email/password form)
  - Signup page (Google button + form + email verification)
  - Forgot password flow
  - Settings → Change password
- [ ] Protected routes:
  - Dashboard, portfolio, chat: require auth
  - Company pages: public (SEO) but analysis requires auth
  - Landing page: public

### 8.2 Rate Limiting & Tiers
- [ ] Implement rate limiting middleware:
  - Free: 5 analyses/day, 100 API calls/hour
  - Pro: 50 analyses/day, 1000 API calls/hour
  - Premium: Unlimited analyses, 5000 API calls/hour
  - Institutional: Custom limits
- [ ] Usage tracking:
  - Count analyses per user per day
  - Display usage in settings page
  - Show upgrade prompt when approaching limit

### 8.3 Billing (Razorpay)
- [ ] Razorpay integration:
  - Create subscription plans
  - Checkout flow
  - Webhook for payment confirmation
  - Subscription management (upgrade, downgrade, cancel)
- [ ] Pricing page:
  - 3 tiers with feature comparison
  - Toggle monthly/annual pricing
  - "Current plan" indicator for logged-in users
  - "Upgrade" CTA buttons

### 8.4 Performance Optimization
- [ ] Backend:
  - Redis caching on frequently accessed data (company profiles, latest prices)
  - Cache invalidation strategy
  - Database query optimization (add indices, use EXPLAIN)
  - Connection pooling configuration
  - Async everywhere (no blocking calls)
- [ ] Frontend:
  - Next.js ISR for company pages (revalidate: 60)
  - React.memo for expensive components
  - Lazy loading for below-fold content
  - Image optimization (next/image)
  - Bundle analysis and code splitting
  - Lighthouse score > 90

### 8.5 Security
- [ ] CORS: whitelist specific origins only
- [ ] Helmet headers (Next.js security headers)
- [ ] Input sanitization (Pydantic strict mode, Zod on frontend)
- [ ] SQL injection: SQLAlchemy parameterized queries (verify no raw SQL)
- [ ] XSS: CSP headers, React's built-in escaping
- [ ] Secrets management: no secrets in code, all via env vars
- [ ] HTTPS enforcement

---

## Phase 9: Polish, Demo & Launch — "Ship It" (Week 11-12)

### 9.1 Testing & Quality
- [ ] Run full test suite: all green
- [ ] Load testing with Locust:
  - 100 concurrent users on dashboard
  - 50 concurrent company page views
  - 20 concurrent screener queries
  - Target: p95 < 500ms for all endpoints
- [ ] Fix all TypeScript strict mode errors
- [ ] Fix all Ruff lint errors
- [ ] Fix all mypy type errors
- [ ] Manual QA: every page, every feature, every edge case

### 9.2 Monitoring & Observability
- [ ] Prometheus metrics:
  - Request count, latency histograms per endpoint
  - Error rate per endpoint
  - Database query latency
  - Redis hit/miss ratio
  - Celery task queue depth
  - Model inference latency
- [ ] Grafana dashboards:
  - System overview: request rate, error rate, latency
  - Data pipeline: collection success rate, freshness
  - AI: inference latency, queue depth, model accuracy
  - Business: DAU, analyses generated, tier breakdown
- [ ] Sentry integration:
  - Backend: all unhandled exceptions
  - Frontend: React error boundaries
  - Source maps upload

### 9.3 Documentation
- [ ] README.md:
  - Project overview with screenshots
  - Quick start: `docker compose up` → access at localhost:3000
  - Architecture overview
  - Tech stack
  - Contributing guide
  - License
- [ ] API.md: Complete API documentation with examples
- [ ] DEPLOYMENT.md: Production deployment guide
- [ ] DATA_SOURCES.md: All data sources with access instructions

### 9.4 Seed Data
- [ ] Seed script with 50 popular Indian companies:
  - RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK, HINDUNILVR...
  - 3 years of financial data each
  - 6 months of news articles
  - Shareholding patterns
  - Pre-computed red flags
  - Pre-computed sentiment
- [ ] Demo portfolio with 15 holdings
- [ ] Sample research reports (pre-generated)

### 9.5 Demo & Launch
- [ ] Record 5-minute demo video:
  - Start: `docker compose up` → everything starts
  - Show dashboard with live data
  - Search RELIANCE → see company page
  - Show red flags on a company with known issues
  - Run smart screener: "profitable IT companies with low debt"
  - Ask research chat a complex question
  - Import portfolio → see X-ray
  - Generate PDF research report
  - Show anomaly alert in real-time
- [ ] Landing page final polish
- [ ] Open source: clean up git history, add LICENSE
- [ ] ProductHunt / HackerNews / r/IndianStockMarket launch

---

## 🧪 Test Coverage Targets

| Area | Target | Files |
|------|--------|-------|
| Collectors (unit) | 95% | `tests/unit/test_*_collector.py` |
| Red Flag Scanner (unit) | 100% | `tests/unit/test_red_flag_scanner.py` |
| Financial Ratios (unit) | 100% | `tests/unit/test_ratio_calculator.py` |
| Screener Engine (unit) | 90% | `tests/unit/test_screener_service.py` |
| Sentiment Model (unit) | 85% | `tests/unit/test_sentiment_model.py` |
| RAG Engine (unit) | 85% | `tests/unit/test_rag_engine.py` |
| API Endpoints (integration) | 90% | `tests/integration/test_*_api.py` |
| Data Pipelines (integration) | 85% | `tests/integration/test_*_pipeline.py` |
| Auth Flow (integration) | 95% | `tests/integration/test_auth.py` |
| Frontend Components | 70% | `__tests__/components/*.test.tsx` |
| E2E Critical Flows | 100% | `__tests__/e2e/*.spec.ts` |

---

## 📝 Definition of Done (For Every Task)

1. ✅ Code written and passes linting (ruff + mypy / ESLint + TSC)
2. ✅ Unit tests written and passing
3. ✅ Integration tests updated if API changed
4. ✅ Error handling: no bare `except`, structured errors, proper HTTP status codes
5. ✅ Logging: structured log for every significant operation
6. ✅ Types: full type hints (Python), strict TypeScript (no `any`)
7. ✅ Documentation: docstrings on all public functions/classes
8. ✅ Code reviewed (even if self-review)
9. ✅ Docker: `docker compose up` still works
10. ✅ No secrets in code

---

*Total estimated tasks: ~250 | Estimated timeline: 12 weeks | This builds a real product, not a portfolio project.*
