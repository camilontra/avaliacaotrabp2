# API de Livraria

## Descrição

API REST desenvolvida com FastAPI para gerenciamento de livros.

A aplicação utiliza PostgreSQL como banco de dados relacional executado em Docker e implementa operações completas de CRUD.

## Tecnologias

- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Pytest

## Executar o banco

```bash
docker compose up -d
```

## Instalar dependências

```bash
pip install -r requirements.txt
```

## Executar a API

```bash
uvicorn main:app --reload
```

Documentação:

```text
http://localhost:8000/docs
```

## Executar os testes

```bash
python -m pytest -v
```

## Funcionalidades

- Criar livro
- Listar livros
- Buscar livro por ID
- Atualizar livro
- Remover livro

## Exemplo de Livro

```json
{
  "titulo": "Clean Code",
  "autor": "Robert C. Martin",
  "preco": 89.90,
  "quantidade": 5
}
```