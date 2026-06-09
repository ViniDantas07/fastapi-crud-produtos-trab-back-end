 API de Gerenciamento de Produtos

 Descrição

Projeto desenvolvido com FastAPI e PostgreSQL para gerenciamento de produtos.

A aplicação implementa operações CRUD completas (Create, Read, Update e Delete), utilizando banco de dados relacional executado em container Docker.

Também foram implementados testes automatizados utilizando Pytest para validação dos endpoints da API.

Tecnologias Utilizadas

* Python 3.11
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker
* Docker Compose
* Pytest

 Estrutura do Projeto

```
app/
├── database.py
├── main.py
├── models.py
├── schemas.py

tests/
└── test_produtos.py

Dockerfile
docker-compose.yml
requirements.txt
README.md
```

 Executando a Aplicação

### 1. Clonar o repositório

```bash
git clone <https://github.com/ViniDantas07/fastapi-crud-produtos-trab-back-end.git>
```

### 2. Executar containers

```bash
docker compose up --build
```

### 3. Acessar a documentação

```
http://localhost:8000/docs
```

## Executando os Testes

```bash
pytest -v
```

Resultado esperado:

```bash
3 passed
```

## Funcionalidades

* Criar produto
* Listar produtos
* Buscar produto por ID
* Atualizar produto
* Remover produto

## Autor

Vinícius Oliveira Dantas
