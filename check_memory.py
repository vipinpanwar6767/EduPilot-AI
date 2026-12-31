"""Offline test: uses a temporary database, no API client and no real history."""
import sys
import sqlite3
import tempfile
import subprocess
from pathlib import Path
from unittest.mock import Mock, patch
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
import memory
agent = Mock(return_value="DA201 costs INR 9,000.")
sys.modules["agent"] = SimpleNamespace(run_agent=agent)
import main

with tempfile.TemporaryDirectory() as tmp:
    memory.DB_PATH = Path(tmp) / "test.db"
    memory.initialize()
    for i in range(6):
        memory.save_turn("a", str(i), "reply")
    assert [r["user"] for r in memory.recent_turns("a")] == ["2","3","4","5"]
    assert memory.recent_turns("b") == []
    memory.save_turn("b", "What's SQL? ' ; DROP TABLE turns; --", "safe")
    memory.clear_session("a")
    assert not memory.recent_turns("a") and memory.recent_turns("b")[0]["assistant"] == "safe"
    with patch("builtins.input", side_effect=["", "/session sql", "DA201?", "exit"]):
        main.main()
    assert agent.call_count == 1
    subprocess.run([sys.executable, "-c", """
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import memory
memory.DB_PATH=Path(sys.argv[2])
memory.initialize()
assert memory.recent_turns('sql')[0]['user']=='DA201?'
""", sys.path[0], str(memory.DB_PATH)], check=True)
    with patch("builtins.input", side_effect=["/session sql", "/history", "How long is it?", "/clear", "no", "quit"]):
        main.main()
    prompt = agent.call_args[0][0]
    assert "DA201?" in prompt and "How long is it?" in prompt and "DROP TABLE" not in prompt
    assert len(memory.recent_turns("sql")) == 2
    with patch("builtins.input", side_effect=["/session sql","/clear","YES","exit"]):
        main.main()
    assert not memory.recent_turns("sql") and agent.call_count == 2
    print("PASS - SQLite storage, restart, session isolation, prompt history and reset")
