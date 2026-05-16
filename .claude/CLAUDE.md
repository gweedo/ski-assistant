# Ski Alpinism Assistant — Claude Code Context

## Project overview
AI assistant for ski alpinism: route evaluation, avalanche risk, weather forecasting.
Stack: Python 3.12, FastAPI, PostgreSQL + pgvector, Docker, Anthropic API.

## Architecture: Domain-Driven Design
Strict layer boundaries — never cross them:

```
domain/       ← pure Python, no frameworks, no I/O
application/  ← use cases, orchestrates domain + output ports (ports.py)
infrastructure/ ← DB, external APIs, LLM clients (implements domain/application ports)
interface/    ← FastAPI routers, Pydantic schemas, DI wiring (Depends())
```

**Rules:**
- Domain never imports from application, infrastructure, or interface.
- Application imports domain + its own `ports.py` — never from infrastructure.
- Infrastructure implements ports defined in application or domain.
- Interface wires everything via `Depends()` in `dependencies.py` — never instantiates repos or clients directly in routers.

## Bounded contexts
- `domain/route/` — RouteManagement: Route, Slope, Waypoint, Gradient, Aspect
- `domain/avalanche/` — AvalancheRisk: Bulletin, RiskLevel, AvalancheProblem
- `domain/weather/` — WeatherForecast: Forecast, HourlyForecast, AlertLevel
- `domain/user/` — UserProfile: User, Role (auth context — JWT to be added)

## Key commands
```bash
# Start full stack
docker compose up --build

# Run only DB (for local dev)
docker compose up db

# Run API locally
PYTHONPATH=src uvicorn ski_assistant.interface.main:app --reload

# Tests
pytest

# Lint + format
ruff check src/ && ruff format src/

# Type check
mypy src/

# New Alembic migration
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Environment
Copy `.env.example` → `.env` and fill in:
- `ANTHROPIC_API_KEY` — required
- `SECRET_KEY` — used for JWT signing, generate with `openssl rand -hex 32`
- `DATABASE_URL` — default points to docker compose DB

## Current phase
Phase 1 — Foundations. Focus: prompt engineering, structured outputs, first /chat endpoint.
See roadmap in project instructions.

## What NOT to do
- Don't write raw SQL — use SQLAlchemy ORM + Alembic migrations.
- Don't put business logic in routers or infrastructure.
- Don't import FastAPI/SQLAlchemy in the domain layer.
- Don't hardcode secrets — always use `settings` from `ski_assistant.config`.
