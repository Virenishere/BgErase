from fastapi import FastAPI
from app.routes.remove import router

app = FastAPI(title="BgErase API")
app.include_router(router, prefix="/api")

@app.get("/")
def home():
    return {
        "message" : "Welcome to BgErase API"
    }