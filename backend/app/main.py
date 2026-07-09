from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from .api.health import router as health_router
from .api.words import router as words_router
from .api.ai import router as ai_router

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
app.include_router(words_router)
app.include_router(ai_router)

@app.get("/")
async def root():
    return {"message": "Welcome to AI English Coach API 🚀"}