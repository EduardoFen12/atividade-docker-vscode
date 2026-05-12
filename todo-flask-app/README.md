# Flask To-Do List com Docker + VS Code Dev Container

## Objetivo

Aplicação simples de lista de tarefas (To-Do List) usando Flask e SQLite, pronta para desenvolvimento em ambiente Docker e VS Code Dev Containers.

## Tecnologias

-   Python 3
-   Flask
-   SQLite
-   Docker
-   VS Code Dev Containers

## Como rodar com Docker

```bash
docker build -t flask-dev-env .
docker run -p 5000:5000 flask-dev-env
```

Acesse: [http://localhost:5000](http://localhost:5000)

## Como abrir no VS Code

1. Instale a extensão "Dev Containers".
2. Abra a pasta do projeto no VS Code.
3. Clique em "Reabrir em Container" quando solicitado.
