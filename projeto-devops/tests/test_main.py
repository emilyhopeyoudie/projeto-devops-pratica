from fastapi.testclient import TestClient
from app.main import app, tarefas

client = TestClient(app)


def setup_function():
    tarefas.clear()


def test_api_funcionando():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["mensagem"] == "API de tarefas funcionando"


def test_criar_tarefa():
    response = client.post(
        "/tarefas",
        json={"titulo": "Estudar DevOps"}
    )

    assert response.status_code == 201
    assert response.json()["titulo"] == "Estudar DevOps"
    assert response.json()["concluida"] is False


def test_listar_tarefas():
    client.post(
        "/tarefas",
        json={"titulo": "Primeira tarefa"}
    )

    response = client.get("/tarefas")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_atualizar_tarefa():
    criar = client.post(
        "/tarefas",
        json={"titulo": "Estudar Python"}
    )

    tarefa_id = criar.json()["id"]

    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": "Estudar DevOps",
            "concluida": True
        }
    )

    assert response.status_code == 200
    assert response.json()["titulo"] == "Estudar DevOps"
    assert response.json()["concluida"] is True


def test_excluir_tarefa():
    criar = client.post(
        "/tarefas",
        json={"titulo": "Tarefa para excluir"}
    )

    tarefa_id = criar.json()["id"]

    response = client.delete(f"/tarefas/{tarefa_id}")

    assert response.status_code == 200
    assert len(tarefas) == 0


def test_atualizar_tarefa_inexistente():
    response = client.put(
        "/tarefas/999",
        json={
            "titulo": "Tarefa inexistente",
            "concluida": True
        }
    )

    assert response.status_code == 404
