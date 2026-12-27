import os
os.environ.update(DB=":memory:", SIM="0", LLM_KEY="")
from fastapi.testclient import TestClient
import app as k

def test_match_flow():
    with TestClient(k.app) as c:
        base = "/api/matches/demo/"
        assert c.get("/api/health").json() == {"status": "ok"}
        r = c.post("/api/auth/signup", json={"email": "a@b.com", "password": "secret1", "name": "A"})
        h = {"Authorization": "Bearer " + r.json()["token"]}
        assert c.post(base + "simulate", headers=h).status_code == 403

        pred = {"innings": 1, "over": 1, "bucket": "6-10"}
        assert c.post(base + "predictions", json=pred, headers=h).status_code == 200
        assert c.post(base + "predictions", json=pred, headers=h).status_code == 409

        for _ in range(12):
            k.bowl()
        balls = c.get(base + "balls?since=2").json()["balls"]
        assert [b["seq"] for b in balls] == list(range(3, 13))
        assert k.scorecard(1)[0]["legal"] == sum(not b["extra"] for b in c.get(base + "balls").json()["balls"])
        assert c.post(base + "predictions", json=pred, headers=h).status_code == 409  # locked

        with c.websocket_connect("/ws?matchId=demo&since=10") as ws:
            assert [ws.receive_json()["seq"] for _ in range(2)] == [11, 12]

        codes = [c.post(base + "chat", json={"text": "go"}, headers=h).status_code for _ in range(6)]
        assert codes == [200] * 5 + [429]
        answer = c.post(base + "ask", json={"question": "who will win?"}, headers=h).json()["answer"]
        assert answer == k.REFUSAL
