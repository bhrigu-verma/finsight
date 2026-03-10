.PHONY: dev test lint build deploy seed migrate clean help

# Colors for terminal output
GREEN  := \033[0;32m
YELLOW := \033[0;33m
RED    := \033[0;31m
NC     := \033[0m

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)%-20s$(NC) %s\n", $$1, $$2}'

# ===========================================
# DEVELOPMENT
# ===========================================
dev: ## Start all services in development mode
	@echo "$(GREEN)🚀 Starting FinSight India...$(NC)"
	cp -n .env.example .env 2>/dev/null || true
	docker compose up --build -d
	@echo "$(GREEN)✅ FinSight is running!$(NC)"
	@echo "   Frontend:  http://localhost:3000"
	@echo "   Backend:   http://localhost:8000"
	@echo "   API Docs:  http://localhost:8000/docs"
	@echo "   pgAdmin:   http://localhost:5050"
	@echo "   MinIO:     http://localhost:9001"
	@echo "   Qdrant:    http://localhost:6333/dashboard"

dev-logs: ## Follow logs for all services
	docker compose logs -f

dev-backend: ## Follow backend logs only
	docker compose logs -f backend celery-worker celery-beat

dev-frontend: ## Follow frontend logs only
	docker compose logs -f frontend

down: ## Stop all services
	docker compose down

clean: ## Stop all services and remove volumes
	@echo "$(RED)⚠️  This will delete all data!$(NC)"
	docker compose down -v --remove-orphans
	@echo "$(GREEN)✅ Cleaned up$(NC)"

restart: ## Restart all services
	docker compose restart

# ===========================================
# DATABASE
# ===========================================
migrate: ## Run database migrations
	docker compose exec backend alembic upgrade head

migrate-create: ## Create a new migration (usage: make migrate-create MSG="add users table")
	docker compose exec backend alembic revision --autogenerate -m "$(MSG)"

migrate-rollback: ## Rollback last migration
	docker compose exec backend alembic downgrade -1

seed: ## Seed database with sample data
	docker compose exec backend python scripts/seed_data.py

# ===========================================
# TESTING
# ===========================================
test: ## Run all backend tests
	docker compose exec backend pytest -v --tb=short

test-cov: ## Run tests with coverage
	docker compose exec backend pytest --cov=app --cov-report=html --cov-report=term-missing -v

test-unit: ## Run only unit tests
	docker compose exec backend pytest tests/unit -v

test-integration: ## Run only integration tests
	docker compose exec backend pytest tests/integration -v

test-frontend: ## Run frontend tests
	docker compose exec frontend npm test

# ===========================================
# LINTING & FORMATTING
# ===========================================
lint: ## Lint backend and frontend
	docker compose exec backend ruff check app/ tests/
	docker compose exec backend mypy app/
	docker compose exec frontend npm run lint

format: ## Format backend code
	docker compose exec backend ruff format app/ tests/
	docker compose exec backend ruff check --fix app/ tests/

# ===========================================
# BUILD & DEPLOY
# ===========================================
build: ## Build production images
	docker compose -f docker-compose.yml -f docker-compose.prod.yml build

deploy: ## Deploy to production
	@echo "$(YELLOW)🚀 Deploying FinSight...$(NC)"
	docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
	@echo "$(GREEN)✅ Deployed!$(NC)"

# ===========================================
# UTILITIES
# ===========================================
shell-backend: ## Open shell in backend container
	docker compose exec backend /bin/bash

shell-db: ## Open psql shell
	docker compose exec postgres psql -U finsight -d finsight

shell-redis: ## Open redis-cli
	docker compose exec redis redis-cli

logs: ## Show all logs
	docker compose logs -f --tail=100
