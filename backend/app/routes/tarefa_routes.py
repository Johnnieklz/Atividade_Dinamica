from fastapi import APIRouter, HTTPException, status
from app.models.tarefa_model import(
    TarefaCreate,
    TarefaResponse,
)

from app.services.tarefa_service import(
    ler_tarefas,
    salvar_tarefa,
    inserir_tarefa,
    listar_tarefa,
    buscar_tarefa_por_id,
    atualizar_status_tarefa,
)

@router.post("/tarefas")
def criar_tarefa(tarefa: TarefaCreate):
    resultado = inserir_tarefa(tarefa.dict())

    if "erro" in resultado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=resultado["erro"]
        )
    return resultado

@router.get("/tarefas", response_model=list[TarefaResponse])
def obter_tarefa():
    return listar_tarefa()

@router.get("/tarefa{id}", response_model=TarefaResponse)
def obter_tarefa(id: int):
    tarefa = buscar_tarefa_por_id(id)

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrado."
        )
    
    if "status" not in tarefa:
        tarefa["status"] = "disponivel"
    
    return tarefa
        
@router.patch("/tarefas/{id}/status")
def atualizar_status(id: int, novo_status):
    resultado = atualizar_status_tarefa(id)

    if "erro" in resultado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=resultado["erro"]
        )

    return resultado

@router.patch("/tarefas/{id}/status")
def atualizar_status(id: int, novo_status: str):
    resultado = atualizar_status_tarefa(id, novo_status)

    if "erro" in resultado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=resultado["erro"]
        )
    return resultado