# Flask To-Do List com Docker + VS Code Dev Container

## Objetivo do projeto

Este projeto demonstra uma aplicacao simples de lista de tarefas usando Flask e SQLite,
preparada para rodar com Docker e tambem dentro do VS Code Dev Containers.

## Tecnologias utilizadas

- Ubuntu 24.04
- Python 3
- Flask
- SQLite
- Docker
- VS Code Dev Containers

## Estrutura principal

```bash
.
├── .devcontainer/
│   ├── devcontainer.json
│   └── Dockerfile
├── app/
│   ├── app.py
│   ├── requirements.txt
│   ├── database.db
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
├── Dockerfile
└── README.md
```

## Como rodar com Docker

Na raiz do projeto, execute:

```bash
docker build -t flask-dev-env .
docker run -p 5001:5001 flask-dev-env
```

Depois abra:

[http://localhost:5001](http://localhost:5001)

## Como abrir no VS Code

1. Instale a extensao `Dev Containers` no VS Code.
2. Abra a pasta do projeto.
3. Execute o comando `Dev Containers: Reopen in Container`.
4. No terminal do container, rode:

```bash
cd /workspace/app
python3 app.py
```

5. Abra a aplicacao em `http://localhost:5001`.
