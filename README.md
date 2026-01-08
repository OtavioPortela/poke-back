# Pokemon API - FastAPI

API básica em FastAPI para gerenciamento de Pokemon.

## Pré-requisitos

- Docker
- Docker Compose

## Como executar

1. Copie o arquivo `env.example` para `.env`:
```bash
cp env.example .env
```

2. Suba os containers:
```bash
docker-compose up --build
```

3. Acesse a API:
- API: http://localhost:8000
- Documentação Swagger: http://localhost:8000/docs
- Documentação ReDoc: http://localhost:8000/redoc
- PostgreSQL: localhost:5432

## Estrutura do Projeto

```
poke-back/
├── main.py              # Arquivo principal da aplicação
├── requirements.txt     # Dependências Python
├── Dockerfile          # Configuração do container FastAPI
├── docker-compose.yml  # Orquestração dos containers
└── env.example         # Exemplo de variáveis de ambiente
```

## Comandos Úteis

- Subir containers: `docker-compose up`
- Subir em background: `docker-compose up -d`
- Parar containers: `docker-compose down`
- Ver logs: `docker-compose logs -f`
- Rebuild: `docker-compose up --build`

