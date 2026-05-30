from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_root_deve_retornar_hello_fastapi():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_get_com_query_parameter_deve_retornar_nome_informado():
    response = client.get("/api/v1/hello?name=Aluno")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello Aluno"}


def test_get_com_path_parameter_deve_retornar_nome_informado():
    response = client.get("/api/v1/hello/Aluno")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello Aluno"}


def test_post_deve_ler_nome_no_corpo_da_requisicao():
    response = client.post(
        "/api/v1/hello",
        json={"name": "Aluno"}
    )

    assert response.status_code == 200
    assert response.json() == {"message": "Hello Aluno"}


def test_post_sem_name_deve_retornar_erro_de_validacao():
    response = client.post("/api/v1/hello", json={})

    assert response.status_code == 422


def test_put_deve_retornar_mensagem_de_recurso_atualizado():
    response = client.put(
        "/api/v1/update",
        json={"name": "Aluno"}
    )

    assert response.status_code == 200
    assert response.json() == {"message": "Recurso atualizado com o nome: Aluno"}


def test_delete_deve_retornar_mensagem_de_recurso_deletado():
    response = client.delete("/api/v1/delete?name=Aluno")

    assert response.status_code == 200
    assert response.json() == {"message": "Recurso deletado com o nome: Aluno"}


def test_patch_deve_retornar_mensagem_de_modificacao_parcial():
    response = client.patch(
        "/api/v1/patch",
        json={"name": "Aluno"}
    )

    assert response.status_code == 200
    assert "parcial" in response.json()["message"]
    assert "Aluno" in response.json()["message"]
