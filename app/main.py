from fastapi import FastAPI
from app.controllers.match_controller import router as match_router

app = FastAPI(
    title="Context Matching Tool",
    description="Rule-based context matching engine",
    version="1.0.0"
)

app.include_router(match_router)
