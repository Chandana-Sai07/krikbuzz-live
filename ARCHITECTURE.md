# Architecture

```
Browser (index.html) --HTTP--> FastAPI (app.py) --SQL--> SQLite (users, balls, preds, chat)
        ^                          |  ^
        |---- WebSocket /ws -------|  |-- simulator task: one ball every 2.5 s, loops forever
                                   |-- LLM (OpenAI-compatible API): commentary lines, moderation, question intent
```

One process runs the API, the WebSocket hub and the simulator.

## Data model
- `users(id, email, name, pw, role)`: role is `fan` or `admin`, checked on the server for every request.
- `balls(seq, loop, innings, over, ball, batter, bowler, runs, extra, wicket, commentary)`: `seq` only ever increases,
  also across loops. `loop` is one run of the demo match, so predictions and scorecards don't collide on replays.
- `preds(user, loop, innings, over, bucket, points)`: unique on (user, loop, innings, over), so no double predictions.
- `chat(id, name, text)`.

## Key decisions
- **Replay:** the client sends its last `seq`. The server joins the live queue and reads missed balls with no `await`
  in between, sends those first, then live ones. The client ignores `seq` values it has seen.
- **Overs and run rate** count legal balls only (wides and no-balls do not count). Overs = legal // 6 . legal % 6.
- **Predictions:** only the next unstarted over is open. An over starts when its first ball is generated, which locks it.
  When the over ends, runs are summed and points are 10 (right bucket), 3 (adjacent), 0.
- **Commentary** is cached per outcome (for example "4 runs") with {batter} and {bowler} placeholders, so a few LLM
  calls cover every ball. It is generated in the background and never blocks the feed. A template line is used first.
  Lines containing digits are rejected.
- **Ask the match:** the LLM only picks an intent (score, top scorer, wickets, player). SQL computes the numbers.
  Anything else is refused. A keyword classifier is the fallback if the LLM is down.
- **Moderation:** a blocklist first, then the LLM (ALLOW or BLOCK). Blocked messages return HTTP 422.
  The rate limit (5 per 10 s per user) runs before moderation.

## Trade-offs and limits
- SQLite and in-memory rate limits mean one instance and one worker. Scaling out needs Postgres, Redis pub/sub,
  and a single simulator (G1 is not implemented).
- The leaderboard and score are refetched by each client after events. At 100,000 fans this would be the first
  thing to push instead, along with socket count and fan-out CPU in the single process.
- Tokens are signed with HMAC and last 24 hours. There is no refresh or revocation.
