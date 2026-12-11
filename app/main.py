from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

# TP5: testing GitHub Actions path filters

@app.get("/")
def root():
    return {"message": "Bonjour de Fatima-Ezzahra - version 2"}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/medicine")
def medicine():
    return {"ok": False}