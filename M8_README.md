# EduPilot AI | FastAPI local demo

Extract into the EduPilot-AI root with the Milestone 7 backend present.
Keep the existing .env, model, Chroma collection and virtual environment.
No existing CLI files need edits. Use one local worker and fictional data only.

## PowerShell in the project root

    python -m pip install -r requirements-api.txt
    python -m pip check
    python check_api.py
    python -m uvicorn api:app --app-dir backend --host 127.0.0.1 --port 8000

The offline check uses a temporary SQLite file and a simulated agent. It deliberately
logs a ValueError and SQLite error. Some package versions print a TestClient
deprecation warning. Look for PASS. Stop Uvicorn with Ctrl+C.

## Test

Open http://127.0.0.1:8000/docs in a browser. Under POST /chat, select Try it out,
replace the request body and select Execute. These calls use your live agent.

    {"session_id":"api_demo","message":"Which course teaches SQL?"}
    {"session_id":"api_demo","message":"How long is it?"}

Check GET /history/api_demo for the latest four exchanges in the shared CLI database.
GET /health only checks the web service. DELETE /history/api_demo?confirm=true
permanently clears every turn of api_demo. Use only on disposable data.

There is no authentication. Keep the service on loopback. Session names are labels.
Existing run_agent fallback text can arrive with HTTP 200. Review the reply.
The API serializes writes. Don't run multiple workers for this learning exercise.
