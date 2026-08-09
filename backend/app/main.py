from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.smtp import router as smtp_router

from app.api.users import router as users_router

app = FastAPI(
    title="ColdMailer API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://79.174.13.52:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router)
app.include_router(smtp_router)


@app.get("/")
async def root():
    return {
        "message": "ColdMailer API работает 🚀",
        "version": "0.1.0",
    }
