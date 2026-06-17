from fastapi import FastAPI

app = FastAPI(title="Autonomous Trading Agent")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
