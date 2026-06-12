def test_criar_livro(client):

    response = client.post(
        "/livros",
        json={
            "titulo": "Python para Iniciantes",
            "autor": "João Silva",
            "preco": 49.90,
            "quantidade": 10
        }
    )

    assert response.status_code == 201

    dados = response.json()

    assert dados["id"] > 0
    assert dados["titulo"] == "Python para Iniciantes"


def test_listar_livros(client):

    client.post(
        "/livros",
        json={
            "titulo": "Livro Teste",
            "autor": "Autor Teste",
            "preco": 30,
            "quantidade": 2
        }
    )

    response = client.get("/livros")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_buscar_livro_por_id(
    client,
    livro_existente
):

    response = client.get(
        f"/livros/{livro_existente['id']}"
    )

    assert response.status_code == 200
    assert response.json()["titulo"] == "Clean Code"


def test_buscar_livro_inexistente(client):

    response = client.get("/livros/999")

    assert response.status_code == 404


def test_atualizar_livro(
    client,
    livro_existente
):

    response = client.put(
        f"/livros/{livro_existente['id']}",
        json={
            "titulo": "Clean Architecture",
            "autor": "Robert C. Martin",
            "preco": 120,
            "quantidade": 8
        }
    )

    assert response.status_code == 200

    dados = response.json()

    assert dados["titulo"] == "Clean Architecture"
    assert dados["preco"] == 120


def test_atualizar_livro_inexistente(client):

    response = client.put(
        "/livros/999",
        json={
            "titulo": "Teste",
            "autor": "Teste",
            "preco": 50,
            "quantidade": 1
        }
    )

    assert response.status_code == 404


def test_deletar_livro(
    client,
    livro_existente
):

    response = client.delete(
        f"/livros/{livro_existente['id']}"
    )

    assert response.status_code == 204


def test_deletar_livro_inexistente(client):

    response = client.delete("/livros/999")

    assert response.status_code == 404


def test_deletar_e_confirmar_remocao(
    client,
    livro_existente
):

    client.delete(
        f"/livros/{livro_existente['id']}"
    )

    response = client.get(
        f"/livros/{livro_existente['id']}"
    )

    assert response.status_code == 404