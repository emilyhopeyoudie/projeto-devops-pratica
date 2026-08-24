from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="To-Do API")


class Tarefa(BaseModel):
    titulo: str
    concluida: bool = False


tarefas = []
proximo_id = 1


@app.get("/")
def inicio():
    return {"mensagem": "API de tarefas funcionando"}


@app.get("/tarefas")
def listar_tarefas():
    return tarefas


@app.post("/tarefas", status_code=201)
def criar_tarefa(tarefa: Tarefa):
    global proximo_id

    nova_tarefa = {
        "id": proximo_id,
        "titulo": tarefa.titulo,
        "concluida": tarefa.concluida
    }

    tarefas.append(nova_tarefa)
    proximo_id += 1

    return nova_tarefa


@app.put("/tarefas/{tarefa_id}")
def atualizar_tarefa(tarefa_id: int, tarefa: Tarefa):
    for item in tarefas:
        if item["id"] == tarefa_id:
            item["titulo"] = tarefa.titulo
            item["concluida"] = tarefa.concluida
            return item

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")


@app.delete("/tarefas/{tarefa_id}")
def excluir_tarefa(tarefa_id: int):
    for item in tarefas:
        if item["id"] == tarefa_id:
            tarefas.remove(item)
            return {"mensagem": "Tarefa excluída com sucesso"}

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")
