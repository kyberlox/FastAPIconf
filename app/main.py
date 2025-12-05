from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .YourPakage import YourPakage_router
import app.logging_config

app = FastAPI(title="Test App API", version="1.0.0")

# Подключаем статические файлы
app.mount("/api/files", StaticFiles(directory="./static"), name="static")

# Подключаем роутеры
app.include_router(YourPakage_router, prefix="/api")

@app.get("/")
async def read_root():
    return {"message": "Welcome to App for API"}
