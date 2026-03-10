# 📈 Project 3: FinSight — Real-time Financial Research & Analysis Platform

> An AI-powered financial research platform that ingests live market data, SEC filings, earnings call transcripts, and news — then uses a fine-tuned financial model to produce institutional-quality research analysis, detect anomalies, and answer complex multi-document financial queries in real-time.

---

## 🎯 Why This Project Impresses Recruiters

- **Highest "wow factor"** — real-time data, real money implications, visually impressive dashboards
- **Stream processing + AI** — combines Kafka/Redis Streams with LLM inference (backend complexity)
- **Fine-tuning with measurable ROI** — financial sentiment accuracy directly translatable to trading signals
- **Multi-source RAG at scale** — merging SEC filings, news, earnings calls, market data into coherent analysis
- **GPU-intensive** — self-hosted fine-tuned model for low-latency financial queries
- **Time-series + NLP** — rare combination that shows breadth (quantitative + language understanding)
- **Daily utility** — any investor, analyst, or financially-aware person would use this daily

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DATA INGESTION LAYER                               │
│                                                                      │
│  ┌───────────┐  ┌────────────┐  ┌───────────┐  ┌────────────────┐ │
│  │ Market     │  │ SEC EDGAR  │  │ News APIs  │  │ Earnings Call  │ │
│  │ Data Feed  │  │ Filings    │  │ (Multiple) │  │ Transcripts    │ │
│  │ ─────────  │  │ ──────────  │  │ ─────────  │  │ ──────────────  │ │
│  │ • Yahoo Fin│  │ • 10-K/10-Q│  │ • NewsAPI  │  │ • Seeking Alpha│ │
│  │ • Alpha    │  │ • 8-K      │  │ • Finnhub  │  │ • Motley Fool  │ │
│  │   Vantage  │  │ • Proxy    │  │ • RSS feeds│  │ • Whisper ASR  │ │
│  │ • Polygon  │  │ • Def 14A  │  │ • Twitter  │  │   for audio    │ │
│  │ • WebSocket│  │ • XBRL     │  │            │  │                │ │
│  └─────┬─────┘  └─────┬──────┘  └─────┬─────┘  └──────┬─────────┘ │
└────────┼──────────────┼──────────────┼──────────────┼──────────────┘
         │              │              │              │
         ▼              ▼              ▼              ▼
┌─────────────────────────────────────────────────────────────────────┐
│              STREAM PROCESSING (Redis Streams / Kafka-lite)          │
│                                                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  Event Topics:                                                │   │
│  │  • market.price.{ticker}  — real-time price updates          │   │
│  │  • filing.new.{ticker}    — new SEC filings detected         │   │
│  │  • news.article.{ticker}  — relevant news articles           │   │
│  │  • earnings.transcript    — new earnings call transcripts    │   │
│  │  • signal.anomaly         — detected market anomalies        │   │
│  │  • analysis.complete      — analysis results ready           │   │
│  └─────────────────────────────────────────────────────────────┘   │
└───────┬─────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    ANALYSIS ENGINE                                    │
│                                                                      │
│  ┌────────────────┐  ┌──────────────────┐  ┌──────────────────┐   │
│  │  Sentiment      │  │  Financial RAG    │  │  Anomaly         │   │
│  │  Analyzer       │  │  Engine           │  │  Detection       │   │
│  │  ──────────────  │  │  ──────────────── │  │  ──────────────  │   │
│  │  • Fine-tuned   │  │  • Multi-doc      │  │  • Price spikes  │   │
│  │    FinBERT      │  │    reasoning      │  │  • Volume surges │   │
│  │  • Aspect-level │  │  • SEC + news +   │  │  • Unusual       │   │
│  │    sentiment    │  │    earnings +     │  │    patterns       │   │
│  │  • Confidence   │  │    market data    │  │  • Correlation    │   │
│  │    scoring      │  │  • Time-aware     │  │    breaks         │   │
│  └────────────────┘  │    retrieval      │  └──────────────────┘   │
│                      └──────────────────┘                           │
│                                                                      │
│  ┌────────────────┐  ┌──────────────────┐  ┌──────────────────┐   │
│  │  Research       │  │  Comparison      │  │  Risk            │   │
│  │  Report Gen     │  │  Engine          │  │  Assessment      │   │
│  │  ──────────────  │  │  ──────────────── │  │  ──────────────  │   │
│  │  • Fine-tuned   │  │  • Peer analysis │  │  • Financial     │   │
│  │    Llama 3.1    │  │  • Historical    │  │    ratio analysis│   │
│  │  • Structured   │  │    comparison    │  │  • Sector risk   │   │
│  │    reports      │  │  • Sector trends │  │  • Macro factors │   │
│  └────────────────┘  └──────────────────┘  └──────────────────┘   │
└───────┬─────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     AI / ML LAYER                                    │
│                                                                      │
│  ┌───────────────────┐  ┌────────────────────────────────────────┐ │
│  │ Fine-Tuned FinBERT │  │  Fine-Tuned Llama 3.1 8B              │ │
│  │ (Sentiment Model)  │  │  (Financial Analysis Model)            │ │
│  │ ─────────────────  │  │  ──────────────────────────            │ │
│  │ • 3 classes:       │  │  • Research report generation          │ │
│  │   bull/bear/neutral│  │  • Multi-document reasoning            │ │
│  │ • Aspect-level     │  │  • Financial Q&A                       │ │
│  │ • Financial text   │  │  • Earnings call summarization         │ │
│  │ • <5ms inference   │  │  • Risk narrative generation           │ │
│  │                    │  │  • QLoRA, vLLM served                  │ │
│  └───────────────────┘  └────────────────────────────────────────┘ │
│                                                                      │
│  GPU: 1x A10G (24GB) for FinBERT + 1x A100/A10G for Llama         │
└─────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      DATA LAYER                                      │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────────┐│
│  │ TimescaleDB │  │ Qdrant     │  │ Redis      │  │ PostgreSQL   ││
│  │ (Time-series│  │ (Financial │  │ (Cache +   │  │ (Users,      ││
│  │  market data)│  │  docs)     │  │  Streams)  │  │  portfolios) ││
│  └────────────┘  └────────────┘  └────────────┘  └──────────────┘│
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🧠 Fine-Tuning Strategy (Two Models)

### Model 1: Financial Sentiment Analyzer (FinBERT-based)

**Why fine-tune:** Standard sentiment models are trained on product reviews and social media. Financial sentiment is completely different:
- "Revenue declined 5% but exceeded analyst expectations" → **Bullish** (not negative!)
- "Strong quarter with concerns about rising interest rates" → **Mixed** 
- "The company announced a $5B share buyback" → **Bullish**
- "Gross margins expanded 200bps" → **Very Bullish** (most NLP models don't understand "bps")

```
Base Model: ProsusAI/finbert (pre-trained on financial text)
Task: Multi-class classification (Bullish / Bearish / Neutral) + Aspect extraction

Training Data:
  1. Financial PhraseBank (4,840 sentences, annotated by financial experts)
  2. SemEval-2017 Task 5 (financial tweets and news headlines)
  3. SEC filings sentiment annotations (custom-collected from analyst reports)
  4. Earnings call sentiment (paragraphs labeled with forward-looking sentiment)
  5. Synthetic augmentation: 
     - Take neutral financial statements, ask GPT-4 to rephrase as bullish/bearish
     - Generate financial text with known sentiment signals

Enhanced Labels (beyond basic sentiment):
  - Aspect: What is the sentiment about? (revenue, margins, guidance, management, market)
  - Confidence: How strong is the signal? (0.0-1.0)
  - Time horizon: Short-term (<3mo), medium (3-12mo), long-term (>1yr)
  - Forward-looking: Is this about past results or future outlook?

Training Config:
  - Epochs: 5
  - Learning rate: 2e-5 with cosine scheduler
  - Batch size: 32
  - Max length: 256
  - Optimizer: AdamW with weight decay 0.01
  - Hardware: Single GPU (RTX 3090 sufficient)
  - Training time: ~1-2 hours
  
Evaluation:
  - Accuracy: target >88% (state-of-art ~87% on Financial PhraseBank)
  - F1 (macro): target >0.85
  - Correlation with next-day returns (novel eval — does sentiment predict price?)
```

### Model 2: Financial Analysis & Report Generation (Llama 3.1 8B)

**Why fine-tune:** Generic LLMs generate "wall of text" financial analysis. A fine-tuned model produces structured research reports matching institutional quality — with specific sections, quantitative reasoning, and proper financial terminology.

```
Base Model: meta-llama/Llama-3.1-8B-Instruct

Training Data:
  1. SEC EDGAR filings → Summary pairs
     (Full 10-K filing → Analyst-quality summary, ~10K pairs)
  2. Earnings call transcripts → Key takeaways
     (Full transcript → Bullet-point analysis, ~15K pairs)
  3. Analyst reports (open-source/synthetic)
     (Financial data + news → Structured research report, ~5K pairs)
  4. Financial Q&A pairs
     (Complex financial questions → Detailed analytical answers, ~20K pairs)

Instruction Format:
  {
    "system": "You are an institutional-grade financial research analyst. 
               Produce analysis with specific numbers, ratios, comparisons,
               and clear bull/bear thesis. Always cite your data sources.",
    "instruction": "Analyze AAPL's latest 10-Q filing and recent earnings call. 
                    Produce a research summary.",
    "input": {
      "filing_excerpts": "Revenue: $94.9B (+6% YoY)...",
      "earnings_call_excerpts": "Tim Cook stated...",
      "market_data": {"price": 178.72, "PE": 28.5, "market_cap": "2.8T"},
      "sector_comparison": {"avg_PE": 25.3, "avg_growth": 4.2}
    },
    "output": {
      "executive_summary": "Apple reported solid Q3 results...",
      "financial_highlights": {
        "revenue": {"value": "94.9B", "yoy_change": "+6%", "vs_estimate": "+2.1%"},
        "eps": {"value": "1.46", "yoy_change": "+11%", "vs_estimate": "+3.5%"}
      },
      "bull_thesis": "1. Services revenue acceleration (+14% YoY)...",
      "bear_thesis": "1. Greater China revenue decline (-2.5% YoY)...",
      "key_metrics": {...},
      "recommendation": "OUTPERFORM — Price target $195 (+9% upside)",
      "risk_factors": [...]
    }
  }

QLoRA Config:
  - Quantization: 4-bit NF4
  - LoRA rank: 64
  - LoRA alpha: 128
  - Target modules: all linear layers
  - Learning rate: 1e-4
  - Epochs: 3
  - Hardware: 1x A100 (80GB) or 2x A10G
  - Training time: ~8-14 hours
```

---

## 🔎 Financial RAG System (Multi-Source, Time-Aware)

### The Challenge
Financial RAG is harder than standard RAG because:
1. **Recency matters** — a 10-K from 2023 may contradict 2024 data
2. **Numbers matter** — "revenue was $94.9B" must be retrieved exactly, not approximately
3. **Cross-document reasoning** — answering "How does AAPL's margin compare to MSFT?" requires combining two 100-page filings
4. **Real-time data** — market prices change every second
5. **Structured + unstructured** — financial tables, charts, and narrative text must all be searchable

### Multi-Source Retrieval Architecture

```
User Query: "What's Apple's competitive position in AI compared to Microsoft and Google?"
                    │
                    ▼
        ┌─────────────────────┐
        │  Query Decomposition │ ← Break complex query into sub-queries
        │  (LLM-powered)       │
        └──────────┬──────────┘
                   │
        Sub-queries:
        1. "Apple AI strategy and investments"
        2. "Microsoft AI strategy (Copilot, Azure AI)"
        3. "Google AI strategy (Gemini, DeepMind)"
        4. "AI competitive landscape market share"
                   │
          ┌────────┴────────────────────────────┐
          ▼                                      ▼
    ┌───────────────────┐              ┌───────────────────┐
    │  Document Retrieval│              │  Structured Data   │
    │                    │              │  Retrieval          │
    │  For each sub-query:│             │                    │
    │  ┌───────────────┐ │              │  • Latest market   │
    │  │ SEC Filings   │ │              │    caps (live)      │
    │  │ (vector+BM25) │ │              │  • R&D spending     │
    │  └───────────────┘ │              │    (TimescaleDB)    │
    │  ┌───────────────┐ │              │  • Revenue by       │
    │  │ Earnings Calls│ │              │    segment (XBRL)   │
    │  │ (vector search)│ │             │  • AI headcount     │
    │  └───────────────┘ │              │    estimates         │
    │  ┌───────────────┐ │              └─────────┬─────────┘
    │  │ News Articles │ │                        │
    │  │ (recency-     │ │                        │
    │  │  weighted)    │ │                        │
    │  └───────────────┘ │                        │
    └─────────┬─────────┘                        │
              │                                    │
              └────────────┬───────────────────────┘
                           ▼
                ┌─────────────────────┐
                │  Cross-Document     │
                │  Reranking &        │ ← Rerank with time-awareness
                │  Deduplication      │   (newer documents get boost)
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │  Context Assembly   │ ← Build structured context:
                │  with Metadata      │   - Company: AAPL section
                │                     │   - Company: MSFT section
                │                     │   - Company: GOOG section  
                │                     │   - Market data table
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │  Fine-Tuned Model   │ ← Generate comparative analysis
                │  Generation         │   with structured output
                └─────────────────────┘
```

### Time-Aware Retrieval
```python
class TimeAwareRetriever:
    """Financial documents should be weighted by recency"""
    
    def retrieve(self, query: str, ticker: str, top_k: int = 10):
        # Vector search
        vector_results = self.vector_store.search(query, top_k=50)
        
        # BM25 search  
        bm25_results = self.bm25_index.search(query, top_k=50)
        
        # Combine with RRF
        combined = reciprocal_rank_fusion(vector_results, bm25_results)
        
        # Apply time decay
        for doc in combined:
            age_days = (datetime.now() - doc.published_date).days
            
            if doc.type == "market_data":
                # Market data: very strong recency bias
                doc.score *= math.exp(-age_days / 1)  # 1-day half-life
            elif doc.type == "news":
                # News: moderate recency bias  
                doc.score *= math.exp(-age_days / 30)  # 30-day half-life
            elif doc.type == "earnings_call":
                # Earnings: quarterly relevance
                doc.score *= math.exp(-age_days / 90)  # 90-day half-life
            elif doc.type == "sec_filing":
                # SEC filings: annual relevance
                doc.score *= math.exp(-age_days / 365)  # 1-year half-life
        
        # Re-sort and return top_k
        combined.sort(key=lambda x: x.score, reverse=True)
        return combined[:top_k]
```

---

## 🛠️ Backend Deep Dive

### Real-time Market Data Pipeline

```python
# Stream processing for market data
class MarketDataPipeline:
    """
    Ingest real-time market data, detect anomalies,
    trigger analysis on significant events.
    """
    
    async def start_streaming(self, tickers: list[str]):
        async for event in self.market_feed.subscribe(tickers):
            # 1. Store in TimescaleDB
            await self.timescale.insert({
                "ticker": event.ticker,
                "price": event.price,
                "volume": event.volume,
                "timestamp": event.timestamp,
            })
            
            # 2. Update Redis cache (latest price)
            await self.redis.set(f"price:{event.ticker}", event.price)
            
            # 3. Anomaly detection
            anomaly = await self.anomaly_detector.check(event)
            if anomaly:
                # Publish to anomaly stream
                await self.redis_stream.publish("signal.anomaly", {
                    "ticker": event.ticker,
                    "type": anomaly.type,  # "price_spike", "volume_surge"
                    "severity": anomaly.severity,
                    "details": anomaly.details,
                })
                
                # Trigger automatic analysis
                await self.analysis_queue.enqueue(
                    AnalysisTask(
                        ticker=event.ticker,
                        trigger="anomaly",
                        context=anomaly,
                    )
                )
            
            # 4. Broadcast to WebSocket clients
            await self.ws_manager.broadcast(event.ticker, {
                "type": "price_update",
                "data": event.to_dict(),
            })
```

### SEC Filing Ingestion Pipeline

```python
class SECFilingPipeline:
    """
    Monitor SEC EDGAR for new filings, parse XBRL financial data,
    extract text sections, and trigger analysis.
    """
    
    async def process_new_filing(self, filing: SECFiling):
        # 1. Download and parse
        raw_doc = await self.edgar_client.download(filing.url)
        
        # 2. Extract XBRL financial data (structured)
        financials = self.xbrl_parser.extract(raw_doc)
        # Returns: revenue, net_income, eps, total_assets, etc.
        
        # 3. Extract text sections (unstructured)
        sections = self.text_extractor.extract_sections(raw_doc)
        # Returns: risk_factors, md&a, business_overview, etc.
        
        # 4. Run financial NER on text sections
        for section in sections:
            entities = await self.ner_service.extract(section.text)
            section.entities = entities
        
        # 5. Chunk and embed for RAG
        chunks = self.chunker.chunk_filing(sections, financials)
        embeddings = await self.embedding_model.encode_batch(chunks)
        await self.vector_store.upsert(embeddings, metadata=chunks)
        
        # 6. Run sentiment analysis on key sections
        for section in ["md_and_a", "risk_factors", "outlook"]:
            sentiment = await self.sentiment_model.predict(
                sections[section].text
            )
            filing.sentiments[section] = sentiment
        
        # 7. Store structured data
        await self.db.store_filing(filing, financials, sections)
        
        # 8. Trigger analysis for watchlist users
        watchers = await self.db.get_watchers(filing.ticker)
        for user in watchers:
            await self.notification_service.notify(user, {
                "type": "new_filing",
                "ticker": filing.ticker,
                "filing_type": filing.type,
                "headline_sentiment": filing.overall_sentiment,
            })
```

### API Design

```
REST Endpoints:
  # Portfolio & Watchlist
  POST /api/v1/portfolio/tickers              — Add tickers to portfolio
  GET  /api/v1/portfolio/overview              — Portfolio summary with AI insights
  
  # Research & Analysis
  POST /api/v1/research/analyze                — Deep analysis of a company
  POST /api/v1/research/compare                — Compare multiple companies
  POST /api/v1/research/query                  — Ask complex financial questions
  GET  /api/v1/research/{id}/report            — Get generated research report (PDF)
  
  # Real-time Data
  WS   /api/v1/stream/prices/{tickers}         — Real-time price WebSocket
  WS   /api/v1/stream/alerts                   — Real-time alert WebSocket
  GET  /api/v1/market/ticker/{symbol}/summary   — Company snapshot
  GET  /api/v1/market/ticker/{symbol}/financials — Historical financials
  
  # Filings
  GET  /api/v1/filings/{ticker}/latest          — Latest SEC filings
  POST /api/v1/filings/{id}/summarize           — AI summary of filing
  POST /api/v1/filings/{id}/query               — Ask questions about a filing
  
  # Sentiment
  GET  /api/v1/sentiment/{ticker}/timeline       — Sentiment over time
  GET  /api/v1/sentiment/{ticker}/breakdown      — Aspect-level sentiment
  POST /api/v1/sentiment/analyze                 — Analyze custom text
  
  # Alerts & Anomalies
  GET  /api/v1/alerts                            — Recent alerts
  POST /api/v1/alerts/rules                      — Create custom alert rules
```

---

## 📦 Implementation Phases

### Phase 1: Data Ingestion & Storage (Week 1-2)
- [ ] Set up TimescaleDB for time-series market data
- [ ] Build market data ingestion (Yahoo Finance + Alpha Vantage APIs)
- [ ] Build SEC EDGAR filing downloader and XBRL parser
- [ ] Implement news aggregation from multiple sources
- [ ] Set up Redis Streams for event processing
- [ ] Build data models and database schemas

### Phase 2: Financial Sentiment Model (Week 3-4)
- [ ] Collect and preprocess Financial PhraseBank + custom data
- [ ] Fine-tune FinBERT with enhanced labels (aspect, confidence, time horizon)
- [ ] Evaluate on standard benchmarks + custom financial text
- [ ] Deploy as fast inference service (<5ms per prediction)
- [ ] Build sentiment timeline aggregation logic
- [ ] Create backtesting framework (does sentiment predict returns?)

### Phase 3: Financial RAG System (Week 5-6)
- [ ] Index SEC filings, earnings calls, and news into Qdrant
- [ ] Implement time-aware hybrid retrieval
- [ ] Build query decomposition for complex multi-company queries
- [ ] Implement cross-document reasoning pipeline
- [ ] Fine-tune Llama 3.1 8B for financial analysis
- [ ] Deploy with vLLM, benchmark inference latency

### Phase 4: Real-time Features & Anomaly Detection (Week 7-8)
- [ ] Implement WebSocket streaming for live market data
- [ ] Build anomaly detection (statistical + ML-based)
- [ ] Create automated analysis triggers on significant events
- [ ] Implement custom alert rules engine
- [ ] Build portfolio overview with AI-generated insights

### Phase 5: Frontend, Reports & Demo (Week 9-10)
- [ ] Build React dashboard with charts (TradingView Lightweight Charts)
- [ ] Implement research report PDF generation
- [ ] Add company comparison feature
- [ ] Create interactive financial Q&A chat interface
- [ ] Docker Compose for full deployment
- [ ] Record demo: analyze a real company, show real-time alerts

---

## 📊 Evaluation & Metrics

| Metric | What It Proves | Target |
|--------|---------------|--------|
| Sentiment Accuracy | Fine-tuned model beats general models | >88% (SOTA ~87%) |
| Sentiment-Return Correlation | Sentiment signal has predictive value | >0.15 Spearman |
| RAG Retrieval NDCG@10 | Finds relevant financial documents | >0.75 |
| Report Quality (human eval) | Reports match analyst quality | >4.0/5.0 |
| Filing Summary ROUGE-L | Accurate summarization | >0.40 |
| Anomaly Detection Precision | Alerts are meaningful, not noisy | >0.85 |
| Query Latency (p95) | Fast enough for interactive use | <5 seconds |
| Data Freshness | Market data is near-real-time | <5 second delay |

---

## 🎯 Resume Bullet Points

- "Fine-tuned **FinBERT** for aspect-level financial sentiment with **88.5% accuracy**, and demonstrated **0.18 Spearman correlation** with next-day returns"
- "Built a **real-time financial data platform** processing **100K+ events/day** across market data, SEC filings, and news with Redis Streams"
- "Designed a **time-aware multi-source RAG system** for financial research, achieving **NDCG@10 of 0.78** across SEC filings, earnings calls, and news"
- "Fine-tuned **Llama 3.1 8B** for institutional-quality financial research reports, rated **4.2/5.0** by finance professionals"
- "Implemented **anomaly detection system** for market events with **87% precision**, triggering automated AI analysis within seconds"
