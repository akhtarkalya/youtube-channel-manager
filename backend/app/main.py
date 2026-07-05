"""FastAPI Application Entry Point"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api.routes import auth, youtube, content, analytics, monetization
from app.db.database import engine, Base

# Create tables on startup
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler"""
    # Startup
    print("🚀 Starting YouTube Channel Manager API")
    yield
    # Shutdown
    print("🛑 Shutting down YouTube Channel Manager API")


# Create FastAPI instance
app = FastAPI(
    title="YouTube Channel Manager API",
    description="AI-powered YouTube channel automation and monetization platform",
    version="1.0.0",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "environment": settings.ENVIRONMENT,
    }


# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(youtube.router, prefix="/api/youtube", tags=["YouTube"])
app.include_router(content.router, prefix="/api/content", tags=["Content Generation"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(monetization.router, prefix="/api/monetization", tags=["Monetization"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to YouTube Channel Manager API",
        "docs": "/docs",
        "openapi_schema": "/openapi.json",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.BACKEND_HOST,
        port=settings.BACKEND_PORT,
        reload=settings.DEBUG,
    )
