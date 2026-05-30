import asyncio
import os

import asyncpg
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def resetar_alunos():
    response = client.delete("/api/v1/alunos/")
    assert response.status_code == 200


def criar_aluno(nome: str, email: str, curso: str):
    return client.post(
        "/api/v1/alunos/",
        json={
            "nome": nome,
            "email": email,
            "curso": curso,
        },
    )


async def contar_alunos_no_banco():
    database_url = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@db:5432/alunos_db",
    )
    conn = await asyncpg.connect(database_url)
    try:
        return await conn.fetchval("SELECT COUNT(*) FROM alunos")
    finally:
        await conn.close()


def test_adicionar_tres_alunos_por_curso():
    resetar_alunos()

    alunos = [
        ("Ana Silva", "ana@example.com", "GES"),
        ("Bruno Lima", "bruno@example.com", "GES"),
        ("Carla Souza", "carla@example.com", "GES"),
        ("Daniel Costa", "daniel@example.com", "GEC"),
        ("Eduarda Alves", "eduarda@example.com", "GEC"),
        ("Felipe Rocha", "felipe@example.com", "GEC"),
    ]

    responses = [criar_aluno(nome, email, curso) for nome, email, curso in alunos]

    assert all(response.status_code == 201 for response in responses)
    assert [response.json()["id"] for response in responses] == [
        "GES1",
        "GES2",
        "GES3",
        "GEC1",
        "GEC2",
        "GEC3",
    ]


def test_listar_alunos():
    resetar_alunos()
    criar_aluno("Ana Silva", "ana@example.com", "GES")
    criar_aluno("Daniel Costa", "daniel@example.com", "GEC")

    response = client.get("/api/v1/alunos/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_buscar_aluno_por_id():
    resetar_alunos()
    create = criar_aluno("Ana Silva", "ana@example.com", "GES")
    aluno_id = create.json()["id"]

    response = client.get(f"/api/v1/alunos/{aluno_id}")

    assert response.status_code == 200
    assert response.json()["id"] == "GES1"
    assert response.json()["nome"] == "Ana Silva"


def test_atualizar_dados_do_aluno():
    resetar_alunos()
    create = criar_aluno("Ana Silva", "ana@example.com", "GES")
    aluno_id = create.json()["id"]

    response = client.patch(
        f"/api/v1/alunos/{aluno_id}",
        json={
            "nome": "Ana Maria Silva",
            "email": "ana.maria@example.com",
        },
    )

    assert response.status_code == 200
    assert response.json()["nome"] == "Ana Maria Silva"
    assert response.json()["email"] == "ana.maria@example.com"
    assert response.json()["id"] == "GES1"


def test_remover_aluno():
    resetar_alunos()
    create = criar_aluno("Ana Silva", "ana@example.com", "GES")
    aluno_id = create.json()["id"]

    delete_response = client.delete(f"/api/v1/alunos/{aluno_id}")
    get_response = client.get(f"/api/v1/alunos/{aluno_id}")

    assert delete_response.status_code == 200
    assert get_response.status_code == 404


def test_id_deletado_nao_e_reutilizado():
    resetar_alunos()
    criar_aluno("Ana Silva", "ana@example.com", "GES")
    criar_aluno("Bruno Lima", "bruno@example.com", "GES")

    delete_response = client.delete("/api/v1/alunos/GES2")
    novo = criar_aluno("Carla Souza", "carla@example.com", "GES")

    assert delete_response.status_code == 200
    assert novo.status_code == 201
    assert novo.json()["id"] == "GES3"


def test_validar_persistencia_no_postgresql():
    resetar_alunos()
    criar_aluno("Ana Silva", "ana@example.com", "GES")
    criar_aluno("Daniel Costa", "daniel@example.com", "GEC")

    total = asyncio.run(contar_alunos_no_banco())
    response = client.get("/api/v1/alunos/")

    assert total == 2
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_resetar_lista_de_alunos():
    resetar_alunos()
    criar_aluno("Ana Silva", "ana@example.com", "GES")

    reset_response = client.delete("/api/v1/alunos/")
    list_response = client.get("/api/v1/alunos/")

    assert reset_response.status_code == 200
    assert list_response.status_code == 200
    assert list_response.json() == []
