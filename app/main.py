from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Live Coding Prometheus Grafana")

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI!", "status": "up"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# Instrument the app for Prometheus
Instrumentator().instrument(app).expose(app)
