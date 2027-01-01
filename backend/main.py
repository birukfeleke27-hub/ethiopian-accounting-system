
from fastapi import FastAPI

app = FastAPI(
    title="Ethiopian Accounting System",
    description="Accounting and financial management API",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Ethiopian Accounting System API",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
