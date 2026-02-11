from fastapi import FastAPI

app = FastAPI(title="Live Coding Prometheus Grafana")

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI!", "status": "up"}


