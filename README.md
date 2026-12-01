# Maims application guide

Maims is a full-stack storefront. The Vue application renders the shop, Django
provides the API and Admin, and PostgreSQL stores application data.

## How a request moves through the application

1. A page URL is matched by Vue Router in `frontend/src/router/index.js`.
2. The selected view and reusable UI components render the storefront. Pinia
   stores hold shared client state; Axios sends API requests.
3. In local development, Vite proxies `/api/v1` and `/media` to Django at
   `http://127.0.0.1:8000`. In a deployed frontend, `VITE_API_URL` sets the API
   base URL when the frontend is built.
4. Django routes `/api/v1/` to the products app. Its views validate requests,
   serializers shape responses, and models read or update PostgreSQL.
5. Uploaded product and gallery media is served from the configured media
   storage. Store content and settings are managed through Django Admin at
   `/admin/`.

## Project map

| Location | Responsibility |
| --- | --- |
| `frontend/src/main.js` | Creates the Vue app, installs Pinia and the router, configures Axios. |
| `frontend/src/router/` | Storefront routes and lazy-loaded page views. |
| `frontend/src/views/` | Homepage, product, account, cart, and checkout pages. |
| `frontend/src/components/` | Reusable storefront interface elements. |
| `frontend/src/stores/` | Shared authentication, cart, currency, site, and wishlist state. |
| `frontend/src/assets/` | Styles and frontend media. |
| `frontend/vite.config.js` | Local development server and API/media proxies. |
| `maims-project/backend/core/` | Django settings, root URL routes, health endpoints, and WSGI/ASGI entry points. |
| `maims-project/backend/products/` | Store models, Admin, API views, serializers, and application URLs. |
| `maims-project/backend/products/migrations/` | Ordered database schema history. Keep migrations: deployed databases depend on them. |
| `maims-project/backend/products/management/commands/` | Scheduled and manual maintenance/sync commands. |
| `scripts/` | Local development/database helpers and the SQLite-to-PostgreSQL migration tool. |
| `docker-compose.yml` | Local PostgreSQL, Django, and Vite services. |
| `.github/workflows/ci-cd.yml` | Backend checks/tests and frontend build on pushes and pull requests. |
| `maims-project/backend/render.yaml` | Render backend, database, and scheduled cleanup service configuration. |
| `frontend/vercel.json` | Frontend hosting/routing configuration. |

## Run locally

The simplest full-stack setup uses Docker Compose from the repository root:

```bash
docker compose up --build
```

The storefront is available at `http://localhost:5173`, the Django API at
`http://localhost:8000`, and PostgreSQL on port `5432`. The Vite proxy connects
the frontend to the local API. Stop the Compose services with `Ctrl+C`; use
`docker compose down` when you want to stop and remove the containers. This
does not remove the named PostgreSQL data volume.

For manual development, start PostgreSQL first (for example,
`docker compose up -d db`), then run Django from `maims-project/backend` and
Vite from `frontend`. Install the dependencies listed in `requirements.txt`
and `package-lock.json`; apply backend schema changes with `python manage.py
migrate`. Set `DEBUG=True` for a local Django run. Keep real credentials in
local environment files, not in source control.

## Change and verification workflow

- **Storefront behavior or UI:** start in the relevant Vue view/component and
  run `cd frontend && npm run build`.
- **API or data behavior:** inspect `products/urls.py`, then the corresponding
  view, serializer, and model. Add a migration for model changes and run the
  focused Django test, then `python manage.py check` and
  `python manage.py makemigrations --check --dry-run`.
- **Admin content or operations:** update the relevant model/Admin code and
  test the affected Admin or API behavior.
- **Before sharing changes:** run backend tests with
  `cd maims-project/backend && python manage.py test`, and build the frontend.
  The GitHub Actions workflow runs backend checks/tests and the frontend build;
  it does not itself deploy the application.

## Deployment and configuration

See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment guidance. The checked-in
platform configuration is in `maims-project/backend/render.yaml`,
`maims-project/backend/railway.json`, and `frontend/vercel.json`. Confirm the
service's configured root directory, build/start commands, environment
variables, and database before deploying; platform dashboard settings can
override repository configuration.

Environment variable examples are in `frontend/.env.example` and
`maims-project/backend/.env.example`. Production secrets belong in the hosting
provider's secret/environment settings, never in committed files.

## Cleanup safety

Do not treat these as disposable junk:

- `maims-project/backend/products/migrations/` contains required schema history.
- `maims-project/backend/db.sqlite3` is an ignored local database and may hold
  data.
- `.venv/`, `frontend/node_modules/`, and `frontend/dist/` are local Python
  dependencies, frontend dependencies, and generated build output. They are
  ignored by Git; removing them affects local setup or requires regeneration.
- Deployment files, scripts, and assets should only be removed after checking
  their references and whether a hosting or maintenance workflow uses them.
