from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum
from app.routers import quotes, auth

app = FastAPI(
    title="DevQuote API",
    description="A REST API serving developer & programming quotes. Built with FastAPI + DynamoDB on AWS Lambda.",
    version="1.0.0",
    contact={"name": "Ash", "url": "https://github.com/ash"},
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(quotes.router)


@app.get("/", tags=["Health"])
async def root():
    return {
        "message": "Welcome to DevQuote API 🚀",
        "docs": "/docs",
        "version": "1.0.0",
    }


@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok"}


# AWS Lambda handler
handler = Mangum(app)
