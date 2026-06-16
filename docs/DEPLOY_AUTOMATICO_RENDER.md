# Deploy automático no Render usando Blueprint

Esta versão já possui um arquivo `render.yaml` na raiz do projeto.

## O que ele cria automaticamente

- `servicehub-v2-db`: banco PostgreSQL.
- `servicehub-auth-v2`: API de autenticação.
- `servicehub-notification-v2`: API de notificações.
- `servicehub-request-v2`: API de solicitações.
- `servicehub-frontend-v2`: frontend estático publicado no Render.

## Passo a passo

1. Suba o projeto para o GitHub.
2. Acesse o Render.
3. Clique em `New +`.
4. Clique em `Blueprint`.
5. Selecione o repositório do ServiceHub.
6. Confirme a criação dos serviços.
7. Aguarde o deploy terminar.

## Links esperados

- Frontend: `https://servicehub-frontend-v2.onrender.com`
- Auth API: `https://servicehub-auth-v2.onrender.com/docs`
- Request API: `https://servicehub-request-v2.onrender.com/docs`
- Notification API: `https://servicehub-notification-v2.onrender.com/docs`

## Observação importante

O arquivo `render.yaml` já configura as variáveis principais, incluindo `DATABASE_URL`, `JWT_SECRET`, `PYTHONPATH` e as URLs públicas usadas pelo frontend.

Caso o Render informe que algum nome de serviço já está em uso, altere o nome no `render.yaml` e atualize as URLs correspondentes nas variáveis do próprio arquivo.
