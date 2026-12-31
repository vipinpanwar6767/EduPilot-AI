"""Offline smoke test. Never opens the real chat database or imports agent.py."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
import sqlite3

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
import api
import memory


def run():
    fake = Mock(return_value="DA201")
    body = {"session_id": "test", "message": "Which course teaches SQL?"}
    with TemporaryDirectory() as folder, patch.object(memory, "DB_PATH", Path(folder) / "test.db"):
        with TestClient(api.create_app(fake)) as client:
            assert client.get("/health").json() == {"status": "ok"}
            assert client.get("/docs").status_code == 200
            assert len(client.get("/openapi.json").json()["paths"]) == 3
            for change in ({"message":"  "}, {"session_id":"bad name"}, {"message":"x"*2001},
                           {"extra":1}, {"message":123}):
                assert client.post("/chat", json={**body, **change}).status_code == 422
            assert client.get("/history/bad%20name").status_code == 422
            assert not fake.called
            assert client.post("/chat", json=body).json()["reply"] == "DA201"
            assert client.post("/chat", json={**body, "message":"How long is it?"}).status_code == 200
            assert "DA201" in fake.call_args.args[0]
            assert client.get("/history/other").json()["turns"] == []
            for i in range(5):
                assert client.post("/chat", json={**body, "message":str(i)}).status_code == 200
            fake.return_value = " "
            assert client.post("/chat", json=body).status_code == 502
            fake.side_effect = ValueError("private info")
            result = client.post("/chat", json=body)
            assert result.status_code == 502 and "private info" not in result.text
            with patch.object(memory, "recent_turns", side_effect=sqlite3.OperationalError()):
                assert client.get("/history/test").status_code == 503
        with TestClient(api.create_app(fake)) as client:
            assert client.delete("/history/test").status_code == 400
            turns = client.get("/history/test").json()["turns"]
            assert [t["user"] for t in turns] == ["1","2","3","4"]
            memory.save_turn("other","q","a")
            assert client.delete("/history/test?confirm=true").status_code == 200
            assert client.get("/history/test").json()["turns"] == []
            assert len(client.get("/history/other").json()["turns"]) == 1
    print("PASS - EduPilot API offline checks")


if __name__ == "__main__":
    run()
