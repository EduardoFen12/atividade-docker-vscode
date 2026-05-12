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

Observacao: se o `docker build` falhar durante o `apt-get update`, o problema pode estar
relacionado a instabilidade temporaria do espelho do Ubuntu 24.04, e nao ao codigo da aplicacao.

## Como rodar localmente

Na raiz do projeto, execute:

```bash
python3 -m pip install -r app/requirements.txt
python3 app/app.py
```

Depois abra:

[http://localhost:5001](http://localhost:5001)

## O que testar

- Abrir a pagina principal
- Adicionar uma nova tarefa
- Confirmar se a tarefa aparece na lista
- Remover uma tarefa
- Recarregar a pagina e verificar se os dados continuam salvos no SQLite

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
