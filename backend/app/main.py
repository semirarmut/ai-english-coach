from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from .api.health import router as health_router
from .api.ai import router as ai_router
from app.vocabulary.api import router as vocabulary_router
from .api.progress import router as progress_router

app = FastAPI(
    title="AI English Coach API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(ai_router)
app.include_router(
    vocabulary_router,
    prefix="/api/v1/words",
    tags=["Words"]
)

app.include_router(
    progress_router,
    prefix="/api/v1/progress",
    tags=["Progress"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to AI English Coach API 🚀"}