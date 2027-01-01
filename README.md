# Krikbuzz Live — Real-Time Cricket Match Centre

A full-stack, AI-assisted prototype of an interactive cricket match dashboard. It combines simulated ball-by-ball events, live scorecards, WebSocket updates, fan predictions, chat and optional AI-generated match insights.

**Stack:** Python · FastAPI · SQLite · WebSockets · JavaScript · HTTPX · Pydantic

> The always-on demo match is simulated. This does not connect to a real cricket score feed.

## What the application demonstrates

| Feature | Implementation |
| --- | --- |
| Match simulation | A synthetic ball event about every 2.5 seconds |
| Scorecard | Server-calculated match statistics and legal-ball counts |
| Real-time updates | WebSocket fan-out and event-sequence replay after reconnect |
| Predictions | Next-over predictions lock when the over starts; leaderboard applies 10/3/0 scoring |
| Fan chat | Rate limiting, a blocklist and optional AI moderation |
| Commentary | Optional LLM-generated commentary with fallback text |
| Ask the match | Intent routing to server-computed match facts, with optional LLM assistance |
| Auth and roles | Signed expiring tokens; fan and admin permissions |

## Architecture

```mermaid
flowchart LR
    U[Browser client] <-->|HTTP API| F[FastAPI]
    U <-->|WebSocket events| W[Realtime hub]
    F --> D[(SQLite)]
    S[Match simulator] --> D
    S --> W
    F --> L[Optional LLM service]
    S --> L
```

The backend produces match events, stores state in SQLite and broadcasts updates to connected clients. AI features are optional; match facts come from stored event data. See the detailed [architecture document](ARCHITECTURE.md).

## Run locally

```bash
git clone https://github.com/Chandana-Sai07/krikbuzz-live.git
cd krikbuzz-live
python -m venv .venv
```

Activate the environment (`.venv\Scripts\Activate.ps1` on PowerShell or `source .venv/bin/activate` on macOS/Linux).

```bash
python -m pip install -r requirements.txt
```

Copy [.env.example](.env.example) to `.env` and configure your own secret and admin credentials. LLM settings are optional; never commit real secrets or API keys. Use a persistent database path if retaining data matters.

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000 --env-file .env
```

Open http://127.0.0.1:8000/ to view the match, create a fan account, make a prediction or use chat. Interactive API docs are at http://127.0.0.1:8000/docs. Admin credentials are created at startup from local configuration.

## Source and testing

| File | Purpose |
| --- | --- |
| [app.py](app.py) | API, simulation, persistence, authentication and real-time services |
| [index.html](index.html) | Browser match dashboard |
| [test_app.py](test_app.py) | Automated tests using an isolated database |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design and implementation details |

```bash
python -m pytest
```

Key endpoints include `/api/health`, `/api/auth/signup`, `/api/auth/login`, `/api/matches` and the match-specific feed, predictions, leaderboard, chat, ask and admin simulation endpoints. WebSocket clients subscribe via `/ws?matchId=demo&since=0`. The interactive API docs provide request and response schemas.

## Status and limitations

The prototype implements the core match, prediction, chat, moderation and optional AI flows. Use one worker; SQLite and in-memory coordination are intended for a single process. A 50-client load test, mobile/accessibility review and multi-instance Redis coordination are not recorded as complete. Signed tokens expire after 24 hours; refresh and revocation are not implemented. The provided tests have not been rerun as part of this documentation update.

**AI assistance:** Claude generated the first version of the backend, browser client, tests and documentation; runtime LLM features are optional. Personal implementation changes and bug fixes have not yet been separately documented.

---
**Chandana Sai Nagella** · [Portfolio](https://chandana-sai07.github.io/) · [LinkedIn](https://www.linkedin.com/in/chandana-sai-nagella/)
