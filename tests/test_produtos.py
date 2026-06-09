from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"mensagem": "API funcionando"}


def test_criar_produto():
    response = client.post(
        "/produtos",
        json={
            "nome": "Mouse",
            "descricao": "Mouse Gamer",
            "preco": 150.0,
            "quantidade": 5
        }
    )

    assert response.status_code == 200

    dados = response.json()

    assert dados["nome"] == "Mouse"
    assert dados["preco"] == 150.0


def test_listar_produtos():
    response = client.get("/produtos")

    assert response.status_code == 200

    assert isinstance(response.json(), list)