from tinydb import TinyDB, Query

DB_PATH = "data/tarefas.json"

db = TinyDB(DB_PATH)

tarefa_tabela = db.table("tarefa")

def salvar_tarefa(tarefa):

    novo_id = gerar_novo_id()

    nova_tarefa = {
        "id": novo_id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "prioridade": tarefa.prioridade,
        "status": "pendente"
    }

    doc_id = tarefa_tabela.insert(nova_tarefa)

    nova_tarefa["id"] = doc_id

    return nova_tarefa

def gerar_novo_id():
    tarefas = tarefa_tabela.all()

    if not tarefas:
        return 1

    maior_id = max(tarefa.get("id", 0) for tarefa in tarefas)

    return maior_id + 1

def inserir_tarefa(tarefa: dict):

    novo_id = gerar_novo_id()

    tarefa["id"] = novo_id
    tarefa["status"] = "pendente"

    tarefa_tabela.insert(tarefa)

    return tarefa

"""
def inserir_tarefa(tarefa: dict):
    Tarefa = Query()

    existe = tarefa_tabela.search(Tarefa.id == tarefa["id"])

    if existe:
        return{"erro": "Tarefa já adicionado!"}
    
    tarefa["status"] = "Pendente"

    tarefa_tabela.insert(tarefa)
    return {"mensagem": "Tarefa adicionada com sucesso!"}
"""
def listar_tarefas():
    tarefas = tarefa_tabela.all()

    for tarefa in tarefas:
        if "status" not in tarefa:
            tarefa["status"] = "pendente"

    return tarefas

def buscar_tarefa_por_id(id: int):
    Tarefa = Query()

    tarefa = tarefa_tabela.get(Tarefa.id == id)

    if not tarefa:
        return {"erro": "Tarefa não encontrada"}
    
    return tarefa

def atualizar_status_tarefa(id: int, novo_status: str):
    Tarefa = Query()

    tarefa = tarefa_tabela.get(Tarefa.id == id)

    if not tarefa:
        return {"erro": "Tarefa não encontrada"}

    tarefa_tabela.update(
        {"status": novo_status},
        Tarefa.id == id
    )

    tarefa_atualizada = tarefa_tabela.get(Tarefa.id == id)

    return tarefa_atualizada