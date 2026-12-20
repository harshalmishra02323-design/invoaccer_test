import os
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(title="Highland Bluff member service")
TENANT = "highland-bluff"

def auth(authorization: str = Header(default="")):
    token = os.getenv("API_TOKEN")
    if token and authorization != f"Bearer {token}":
        raise HTTPException(401, "unauthorized")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/ready")
def ready():
    return {"status": "ready"}

@app.get("/")
def root():
    return {"service": "highland-bluff", "docs": "/docs"}
