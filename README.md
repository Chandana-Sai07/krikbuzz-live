# Krikbuzz Live

A live cricket match centre: always-on demo match (`demo`), WebSocket fan-out with replay, predictions and
leaderboard, fan chat with AI moderation, AI commentary and "Ask the match". Python, FastAPI, SQLite, one HTML page.

## Setup
    pip install -r requirements.txt
    cp .env.example .env        # fill in the values
    set -a; source .env; set +a
    uvicorn app:app --host 0.0.0.0 --port 8000
    pytest

Use one worker. Put `DB` on a persistent disk on your host, and pick a host that doesn't sleep.

## Test logins
- Admin: the `ADMIN_EMAIL` / `ADMIN_PASSWORD` you set (created at startup). Needed for `POST /api/matches/demo/simulate`.
- Fan: sign up in the app, or add a fan here: `fan@example.com` / `<password you created>`.

## Feature status
| Item | Status |
|---|---|
| M1 Auth and roles | Done |
| M2 Live feed, scorecard | Done |
| M3 Realtime and replay | Done, load test with 50 clients still to do |
| M4 Predictions, leaderboard | Done |
| M5 Chat, rate limit, moderation | Done |
| M6 Commentary and Ask | Done |
| M7 Responsive, states, a11y basics | Basic, needs a manual pass on a phone |
| G1 Redis, 2 instances | Not done |
| G2 Innings summary | Done |
| Bonus | Not done |

## AI usage log
- Claude was used to generate the first version of the backend, client, tests and docs.
- Runtime LLM use: commentary lines, chat moderation, question intent, innings summary.
- TODO: add your own entries for what you changed and why, and which bugs you fixed.

## Endpoints
As in the brief: `/api/health`, `/api/auth/signup`, `/api/auth/login`, `/api/matches`, `/api/matches/:id/balls?since=`,
`/ws?matchId=&since=`, `/api/matches/:id/predictions`, `/leaderboard`, `/chat`, `/ask`, `/simulate` (admin).
