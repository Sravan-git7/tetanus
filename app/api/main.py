from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Commerce Intelligence Network API",
    version="1.0",
    description="API for orchestrating the CIN recommendation pipeline."
)

# Mount the routes
app.include_router(router)
