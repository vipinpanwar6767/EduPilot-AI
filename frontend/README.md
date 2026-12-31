# EduPilot web client

Local demo for the Milestone 8 FastAPI backend. Use Node 22.12+ or Node 24.
Extract into EduPilot-AI. Run both terminals from that directory.

Terminal 1 (Python venv activated)

    python -m uvicorn api:app --app-dir backend --host 127.0.0.1 --port 8000

Terminal 2

    cd frontend
    npm ci
    npm run dev

Open http://127.0.0.1:5173 in a browser. Check API online, click Explore skills,
then send the question. Follow up with "What is its duration?" and check 5 weeks.
Reload and click the sidebar title. Use Open by session ID for existing CLI chats.
Use a new disposable session for the deletion test. Delete removes ALL its turns.

The browser remembers chat titles, IDs and theme. Only the last four exchanges
are returned via FastAPI. Older turns remain in SQLite. Use fictional data only.
The Vipin profile is a display label. There is no login or access control.
The PDF label refers to the existing catalogue. Citations are text from the agent.
The Vite development proxy routes /api to the local backend. No browser API key.
npm run build checks the production bundle. Static hosting needs separate API
routing and authentication before public use. Keep both servers local.
