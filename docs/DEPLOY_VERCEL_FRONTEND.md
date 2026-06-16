# Deploy opcional do frontend na Vercel

A versão recomendada é publicar tudo no Render usando `render.yaml`.

Se quiser publicar somente o frontend na Vercel:

1. Suba o projeto no GitHub.
2. Na Vercel, clique em `Add New Project`.
3. Selecione o repositório.
4. Em `Root Directory`, selecione `frontend`.
5. A Vercel detectará Vite.
6. O arquivo `frontend/vercel.json` já define:
   - `buildCommand`: `npm run build`
   - `outputDirectory`: `dist`
   - rewrite para SPA React.

O arquivo `frontend/.env.production` já aponta para as URLs esperadas dos serviços no Render:

- `https://servicehub-auth-v2.onrender.com`
- `https://servicehub-request-v2.onrender.com`
- `https://servicehub-notification-v2.onrender.com`

Se você mudar os nomes dos serviços no Render, atualize esse arquivo antes de subir para o GitHub.
