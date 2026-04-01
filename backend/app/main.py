# backend/app/main.py
from fastapi import FastAPI
from app.routes.tarefa_routes import router as tarefas_router

app = FastAPI(title="API de Tarefas")

# Incluindo o router das tarefas
app.include_router(tarefas_router)