from fastapi import FastAPI
from app.routes.tarefa_routes import router as tarefas_router

app = FastAPI(
    title="Tarefas API",
    description="API para gerenciamento de tarefas",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"message": "Tarefas API funcionando"}

app.include_router(tarefas_router)