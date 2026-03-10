<div align="center">
  <h1>📈 FinSight</h1>
  <p><strong>India's Smartest Equity Research Platform</strong></p>
  <p>AI-powered Indian market intelligence — real-time NSE/BSE data, FII/DII flows, smart screeners, sentiment analysis, and portfolio tracking.</p>

  <p>
    <img src="https://img.shields.io/badge/python-3.12-blue" alt="Python" />
    <img src="https://img.shields.io/badge/next.js-14-black" alt="Next.js" />
    <img src="https://img.shields.io/badge/fastapi-0.110-green" alt="FastAPI" />
    <img src="https://img.shields.io/badge/docker-compose-blue" alt="Docker" />
    <img src="https://img.shields.io/badge/license-MIT-yellow" alt="License" />
  </p>
</div>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Live Market Data** | Real-time quotes from NSE & BSE with WebSocket streaming |
| 💰 **FII/DII Flow Tracking** | Monitor institutional activity with bullish/bearish signal detection |
| 🔍 **Smart Stock Screener** | 8 preset screens + natural language queries ("large cap IT under PE 25") |
| 🧠 **AI Sentiment Analysis** | FinBERT-powered news sentiment scoring per stock |
| 🚩 **Red Flag Detection** | Auto-detect promoter pledging, auditor changes, governance risks |
| 📁 **Portfolio Tracking** | Import from Zerodha/Groww CSV. Real-time P&L, sector allocation |
| 📝 **AI Research Reports** | LLM-generated comprehensive equity research reports |
| 🔔 **Smart Alerts** | Price, volume, sentiment, and red flag alert rules |

## 🏗️ Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Next.js    │────▶│    Nginx     │────▶│   FastAPI    │
│   Frontend   │     │  (Reverse    │     │   Backend    │
│  (React 18)  │     │   Proxy)     │     │  (Python)    │
└──────────────┘     └──────────────┘     └──────┬───────┘
                                                  │
                     ┌────────────────────────────┼────────────┐
                     │                            │            │
              ┌──────▼──────┐  ┌──────────┐  ┌───▼────┐  ┌────▼───┐
              │  PostgreSQL │  │  Redis    │  │ Celery │  │  NSE/  │
              │ +TimescaleDB│  │ (Cache+   │  │Workers │  │  BSE   │
              │             │  │  Broker)  │  │ +Beat  │  │  APIs  │
              └─────────────┘  └──────────┘  └────────┘  └────────┘
```

## 🚀 Quick Start (One-Click Docker)

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) & Docker Compose
- 4GB RAM minimum

### 1. Clone & Configure

```bash
git clone https://github.com/your-org/finsight.git
cd finsight

# Copy environment file
cp .env.example .env

# Generate a secure JWT secret
echo "JWT_SECRET=$(openssl rand -hex 32)" >> .env
```

### 2. Start Everything

```bash
# Build and start all services
make build
make up

# Or directly with docker compose
docker compose up -d --build
```

### 3. Initialize Database

```bash
# Run migrations
make migrate

# Seed with Nifty 50 companies
make seed
```

### 4. Access the App

| Service | URL |
|---------|-----|
| 🌐 Frontend | [http://localhost](http://localhost) |
| ⚡ API Docs | [http://localhost/api/docs](http://localhost/api/docs) |
| 🏥 Health Check | [http://localhost/api/v1/health](http://localhost/api/v1/health) |

## 🛠️ Development Setup

### Backend

```bash
cd backend
pip install poetry
poetry install

# Start with hot reload
poetry run uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# → http://localhost:3000
```

### Celery Workers

```bash
cd backend
poetry run celery -A app.celery_app worker --loglevel=info
poetry run celery -A app.celery_app beat --loglevel=info
```

## 📁 Project Structure

```
finsight/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # Route handlers
│   │   ├── collectors/       # NSE, BSE, News, FII/DII data collectors
│   │   ├── core/            # Exceptions, logging, security
│   │   ├── db/              # Database session, Redis client
│   │   ├── middleware/       # Auth dependencies, error handlers
│   │   ├── models/          # SQLAlchemy models (15+ tables)
│   │   ├── schemas/         # Pydantic v2 request/response schemas
│   │   ├── services/        # Business logic layer
│   │   ├── tasks/           # Celery async tasks
│   │   ├── config.py        # Environment configuration
│   │   ├── main.py          # FastAPI app factory
│   │   └── celery_app.py    # Celery configuration
│   ├── alembic/             # Database migrations
│   ├── scripts/             # Seed data, utilities
│   ├── tests/               # pytest test suite
│   ├── Dockerfile           # Multi-stage (dev/prod)
│   └── pyproject.toml       # Poetry dependencies
├── frontend/
│   ├── src/
│   │   ├── app/             # Next.js 14 App Router pages
│   │   ├── components/      # UI components (shadcn + Aceternity)
│   │   ├── hooks/           # TanStack Query hooks
│   │   ├── lib/             # API client, utilities
│   │   ├── providers/       # React context providers
│   │   └── stores/          # Zustand state management
│   ├── Dockerfile
│   └── package.json
├── infra/
│   ├── nginx/nginx.conf     # Reverse proxy + rate limiting
│   └── postgres/init.sql    # TimescaleDB setup
├── docker-compose.yml       # Full stack orchestration
├── Makefile                 # Dev/deploy commands
└── .github/workflows/       # CI/CD pipeline
```

## 🔧 Tech Stack

### Backend
- **Python 3.12** with **FastAPI** — async-first API framework
- **SQLAlchemy 2.0** — async ORM with PostgreSQL + TimescaleDB
- **Celery** + **Redis** — distributed task queue (8 scheduled jobs)
- **Pydantic v2** — data validation and serialization
- **structlog** — structured JSON logging
- **Alembic** — database migrations

### Frontend
- **Next.js 14** — App Router with React Server Components
- **TypeScript** — end-to-end type safety
- **shadcn/ui** — Radix primitives + Tailwind CSS
- **Aceternity UI** — Spotlight, BackgroundBeams, TextGenerateEffect
- **TradingView Lightweight Charts** — professional candlestick/line charts
- **Recharts** — bar charts, pie charts
- **TanStack Query v5** — server state management
- **Zustand** — client state management
- **Framer Motion** — animations

### Infrastructure
- **PostgreSQL 16** + **TimescaleDB** — time-series optimized
- **Redis 7** — caching, Celery broker, rate limiting
- **Docker Compose** — one-command deployment
- **Nginx** — reverse proxy, rate limiting, security headers

## 📊 Data Sources

| Source | Data | Update Frequency |
|--------|------|-----------------|
| NSE API | Quotes, indices, market status | 1 minute |
| BSE API | Announcements, board meetings | 15 minutes |
| RSS Feeds | Market news (Moneycontrol, ET, LiveMint) | 5 minutes |
| NSE Reports | FII/DII activity | 30 minutes |

## 🧪 Testing

```bash
# Backend tests
cd backend
poetry run pytest -v

# With coverage
poetry run pytest --cov=app --cov-report=html

# Frontend type checking
cd frontend
npx tsc --noEmit
```

## 📈 Screener Presets

| Preset | Strategy |
|--------|----------|
| `value_picks` | Low PE, low P/B, high ROE |
| `growth_stocks` | High revenue growth, expanding margins |
| `dividend_aristocrats` | High dividend yield, consistent payers |
| `safe_largecaps` | Large cap, low debt, stable earnings |
| `fii_favorites` | High FII holding, quality filters |
| `promoter_pledging_risk` | High promoter pledging — avoid list |
| `nifty50_undervalued` | Nifty 50 stocks trading below intrinsic value |
| `small_cap_gems` | Small caps with strong fundamentals |

## ⚠️ Disclaimer

FinSight is for **informational and educational purposes only**. It is not SEBI registered and does not constitute investment advice. Always consult a qualified financial advisor before making investment decisions.

## 📄 License

MIT © FinSight
