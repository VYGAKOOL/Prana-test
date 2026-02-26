from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, profile

app = FastAPI(
    title="Profile API",
    description="User registration, login, and PDF profile download.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(profile.router)


@app.get("/health", tags=["health"])
async def health_check() -> dict:
    return {"status": "ok"}
