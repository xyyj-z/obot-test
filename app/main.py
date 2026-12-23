from fastapi import FastAPI
from obot_rag.router import router as obot_router

app = FastAPI(title="obot-test", version="0.1.0")
app.include_router(obot_router)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
