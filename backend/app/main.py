from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings

# Create the FastAPI application instance.
# This is the core object — we attach all routes, middleware, and config to it.
app = FastAPI(
    title="Car Wash Booking API",
    description="Backend API for the Car Wash Booking & Queue Management System",
    version="0.1.0",
)

# --- CORS Middleware ---
# The frontend runs on port 5173, the backend on port 8000.
# Browsers block cross-origin requests by default (security feature).
# This middleware tells browsers: "requests from these origins are allowed."
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],   # Allow all HTTP methods (GET, POST, PATCH, DELETE)
    allow_headers=["*"],   # Allow all headers (including Authorization for JWT later)
)


@app.get("/api/health")
def health_check():
    """
    A simple endpoint to verify the API is running.

    This is the first endpoint we build. It takes no input and returns
    a fixed JSON response. Later, we could expand this to check the
    database connection too.
    """
    return {"status": "healthy"}
