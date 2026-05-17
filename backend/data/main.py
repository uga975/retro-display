from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="Retro Display API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- API ----------
@app.get("/api/health")
def health():
    return {"status": "ok", "service": "retro-display"}


@app.get("/api/state")
def get_state():
    return {
        "active_channel": "clock",
        "tasks": [
            {"id": 1, "text": "Avanzar TFG", "done": False},
            {"id": 2, "text": "Entreno PPL - Push", "done": False},
            {"id": 3, "text": "Probar monitor retro", "done": True},
        ],
        "message": "Let's build something cool",
    }


# ---------- Static frontend (servirá el build de React) ----------
FRONTEND_DIST = Path(__file__).parent.parent / "frontend" / "dist"
if FRONTEND_DIST.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")

    @app.get("/{full_path:path}")
    def serve_frontend(full_path: str):
        return FileResponse(FRONTEND_DIST / "index.html")