from fastapi import FastAPI
from app.routers import items

app = FastAPI(title = "Multi-Hazard API", version="1.0")

# Include routers
app.include_router(items.router, prefix="/items", tags=["items"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Multi-Hazard API"}
