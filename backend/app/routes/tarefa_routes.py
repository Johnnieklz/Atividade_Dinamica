# backend/app/routes/tarefa_routes.py
from fastapi import APIRouter, HTTPException, status
from app.models.tarefa_model import TarefaCreate, TarefaResponse
from app.services.tarefa_service import (
    salvar_tarefa,
    inserir_tarefa,
    listar_tarefas,
    buscar_tarefa_por_id,
    atualizar_status_tarefa,
)

router = APIRouter()

# Criar nova tarefa
@router.post("/tarefas", response_model=dict)
def criar_tarefa(tarefa: TarefaCreate):
    resultado = inserir_tarefa(tarefa.dict())
    if "erro" in resultado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=resultado["erro"]
        )
    return resultado

# Listar todas as tarefas
@router.get("/tarefas", response_model=list[TarefaResponse])
def obter_tarefas():
    return listar_tarefas()

# Obter tarefa por ID
@router.get("/tarefas/{id}", response_model=TarefaResponse)
def obter_tarefa(id: int):
    tarefa = buscar_tarefa_por_id(id)
    if "erro" in tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=tarefa["erro"]
        )
    if "status" not in tarefa:
        tarefa["status"] = "disponivel"
    return tarefa

# Atualizar status da tarefa
@router.patch("/tarefas/{id}/status")
def atualizar_status(id: int, novo_status: str):
    resultado = atualizar_status_tarefa(id, novo_status)
    if "erro" in resultado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=resultado["erro"]
        )
    return resultado