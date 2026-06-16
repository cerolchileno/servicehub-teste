# Deploy no Render — ServiceHub V2

Sugestão de deploy simples:

- `auth-service`: Web Service no Render com Dockerfile.
- `request-service`: Web Service no Render com Dockerfile.
- `notification-service`: Web Service no Render com Dockerfile.
- `postgres`: Render PostgreSQL.
- `frontend`: Vercel ou Render Static Site.

## Variáveis de ambiente

### Auth Service

```text
DATABASE_URL=<External/Internal Database URL do Render PostgreSQL>
JWT_SECRET=servicehub-secret
PYTHONPATH=/app
PORT=8002
```

### Request Service

```text
DATABASE_URL=<External/Internal Database URL do Render PostgreSQL>
NOTIFICATION_SERVICE_URL=<URL pública do notification-service>
PYTHONPATH=/app
PORT=8000
```

### Notification Service

```text
DATABASE_URL=<External/Internal Database URL do Render PostgreSQL>
PYTHONPATH=/app
PORT=8001
```

### Frontend

```text
VITE_AUTH_API_URL=<URL pública do auth-service>
VITE_REQUEST_API_URL=<URL pública do request-service>
VITE_NOTIFICATION_API_URL=<URL pública do notification-service>
```

## Passo a passo resumido

1. Suba o projeto para o GitHub.
2. Crie um PostgreSQL no Render.
3. Crie um Web Service para `auth-service` apontando para a pasta `auth-service`.
4. Crie um Web Service para `request-service` apontando para a pasta `request-service`.
5. Crie um Web Service para `notification-service` apontando para a pasta `notification-service`.
6. Configure as variáveis de ambiente em cada serviço.
7. Publique o frontend no Vercel ou Render.
8. Informe no trabalho o link final da aplicação publicada.
