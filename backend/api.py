"""EduPilot local HTTP API. Start from the project root using --app-dir backend."""
from contextlib import asynccontextmanager
from threading import Lock
from typing import Annotated
import logging
import sqlite3

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, StringConstraints

import memory

Session = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9_-]{1,40}$")]
Message = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
log = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    session_id: Session
    message: Message


class ChatResponse(BaseModel):
    session_id: str
    reply: str


class Turn(BaseModel):
    user: str
    assistant: str


class History(BaseModel):
    session_id: str
    turns: list[Turn]


def live_agent(prompt):
    # Loading the real agent only on chat lets local tests run without keys.
    from agent import run_agent
    return run_agent(prompt)


def create_app(respond=live_agent):
    @asynccontextmanager
    async def lifespan(app):
        memory.initialize()
        yield

    app = FastAPI(title="EduPilot AI", version="0.8.0", lifespan=lifespan,
                  description="Single-user development server. Use fictional data only.")
    # Keep read, model call and save ordered on this single-worker demo server.
    write_lock = Lock()

    @app.exception_handler(sqlite3.Error)
    async def database_error(request, exc):
        log.warning("SQLite failure (%s)", type(exc).__name__)
        return JSONResponse(status_code=503, content={"detail": "Chat storage unavailable."})

    @app.get("/health")
    def health():
        """Check that the server is running. Does not call Gemini."""
        return {"status": "ok"}

    @app.post("/chat", response_model=ChatResponse)
    def chat(body: ChatRequest):
        """Send one question with up to four previous turns from this session."""
        with write_lock:
            turns = memory.recent_turns(body.session_id)
            prompt = memory.build_prompt(body.message, turns)
            try:
                answer = respond(prompt)
            except Exception as exc:
                log.warning("Agent failed (%s)", type(exc).__name__)
                raise HTTPException(502, "Agent failed. Check local configuration.") from None
            if not isinstance(answer, str) or not answer.strip():
                raise HTTPException(502, "The agent returned no text.")
            memory.save_turn(body.session_id, body.message, answer.strip())
            return ChatResponse(session_id=body.session_id, reply=answer.strip())

    @app.get("/history/{session_id}", response_model=History)
    def history(session_id: Session):
        """Show the latest four completed exchanges in reading order."""
        return History(session_id=session_id, turns=memory.recent_turns(session_id))

    @app.delete("/history/{session_id}")
    def clear(session_id: Session, confirm: bool = Query(False)):
        """Delete ALL saved turns for this session only. Requires confirm=true."""
        if not confirm:
            raise HTTPException(400, "Set confirm=true to clear this session.")
        with write_lock:
            memory.clear_session(session_id)
        return {"session_id": session_id, "cleared": True}

    return app


app = create_app()
