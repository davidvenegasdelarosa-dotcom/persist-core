from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine

app = FastAPI(
	title = "Persist Core", description = "Motor de conversaciones y memoria compartida de Persist", version = "0.1.0"
)

@app.get("/")
async def root():
	return{
		"project": "Persist Core", "status": "running", "message": "El mediador está funcionando correctamente"
	}

@app.get("/health")
async def health():
	return{
		"status": "healthy"
	}

@app.get("/db-check")
async def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return{"database": "connected"}
