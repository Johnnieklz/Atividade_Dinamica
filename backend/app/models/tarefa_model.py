from pydantic import BaseModel, Field

class TarefaCreate(BaseModel):
    titulo: str = Field(min_length=2, max_length=250)
    descricao: str = Field(min_length=2, max_length=250)
    prioridade: str 

class TarefaResponse(BaseModel):
    id: int
    titulo: str
    descricao: str 
    prioridade: str
    status: str

