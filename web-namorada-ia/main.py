from fastapi import FastAPI
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import redis
import os
from dotenv import load_dotenv

# Carregar variáveis do .env
load_dotenv()

app = FastAPI()

# Configuração do Banco SQL
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Configuração do Redis
REDIS_URL = os.getenv("REDIS_URL")
redis_client = redis.Redis.from_url(REDIS_URL)

@app.get("/")
def raiz():
    return {"mensagem": "Olá, Deep! Servidor rodando perfeitamente."}

# NOVO ENDPOINT DE TESTE
@app.get("/teste-db")
def testar_db():
    try:
        # Testar PostgreSQL
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        postgres_status = "Conectado ✅"
    except Exception as e:
        postgres_status = f"Erro: {str(e)}"

    try:
        # Testar Redis
        redis_client.ping()
        redis_status = "Conectado ✅"
    except Exception as e:
        redis_status = f"Erro: {str(e)}"

    return {
        "postgresql": postgres_status,
        "redis": redis_status
    }