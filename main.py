from fastapi import FastAPI

from src.api.routes import router


app = FastAPI(title="Flashcards App")

app.include_router(router, prefix="/api")
