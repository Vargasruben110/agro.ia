# backend/main.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AgroIA API", description="IA para asistencia agronómica")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"mensaje": "¡Bienvenido a AgroIA!"}

@app.post("/ask")
def ask_agronomy(query: QueryRequest):
    # Aquí irá la lógica de la IA
    respuesta = f"Gracias por preguntar: '{query.question}'. Esta funcionalidad se activará pronto."
    return {"respuesta": respuesta}