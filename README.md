# django-gunicorn-nginx-docker

> A production-ready Django starter you can deploy with one command — **Django + Gunicorn + Nginx + PostgreSQL**, wired together with Docker Compose.

This template gives you the boring-but-essential production plumbing so you can focus on your app:

- **Gunicorn** serving Django over a Unix socket
- **Nginx** as a reverse proxy handling TLS-ready routing, static, and media files
- **PostgreSQL** as the database
- **WhiteNoise** for compressed static file serving
- Non-root container user, multi-stage build, and a healthcheck endpoint
- 12-factor configuration via environment variables

📖 Full walkthrough and the reasoning behind each piece: **[django-deployment.com/deploy](https://django-deployment.com/deploy)**

## Quickstart

```bash
# 1. Use this template (or clone it)
git clone https://github.com/django-deployment/django-gunicorn-nginx-docker.git
cd django-gunicorn-nginx-docker

# 2. Create your env file
cp .env.example .env
# edit .env and set DJANGO_SECRET_KEY + database credentials

# 3. Build and run
docker compose up --build
```

The app is now available at **http://localhost:8000**, with a health check at **http://localhost:8000/healthz/**.

## Architecture

```
        ┌─────────┐      ┌──────────┐      ┌──────────────┐
client →│  Nginx  │ ───▶ │ Gunicorn │ ───▶ │   Django     │
        │  :8000  │ sock │ (web)    │ wsgi │   (config)   │
        └─────────┘      └──────────┘      └──────┬───────┘
              static/media                        │
                                            ┌──────▼───────┐
                                            │  PostgreSQL  │
                                            └──────────────┘
```

- Nginx terminates client connections and proxies dynamic requests to Gunicorn over a shared Unix socket.
- Static files are collected to a shared volume and served by Nginx (with WhiteNoise as a fallback).
- The entrypoint runs migrations and `collectstatic` before Gunicorn starts.

## Project layout

```
.
├── config/              # Django project (settings, urls, wsgi/asgi)
├── nginx/               # Nginx reverse-proxy config
├── Dockerfile           # Multi-stage build, non-root runtime
├── docker-compose.yml   # web + nginx + db
├── entrypoint.sh        # migrate → collectstatic → gunicorn
├── gunicorn.conf.py     # Gunicorn tuning
├── requirements.txt
└── .env.example
```

## Configuration

All configuration is read from environment variables (see `.env.example`):

| Variable | Description |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key — generate a unique one. |
| `DJANGO_DEBUG` | `0` in production, `1` for local debugging. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames. |
| `DATABASE_URL` | Full Postgres URL, e.g. `postgres://user:pass@db:5432/app`. |

## Going to production

This template is a solid foundation. Before you go live, walk through the **[production checklist](https://django-deployment.com/production-checklist)** — TLS, secret management, `ALLOWED_HOSTS`, logging, and backups all matter. For troubleshooting common issues (502s, static files not loading), see **[Fix Issues](https://django-deployment.com/fix-issues)**.

## License

Released under the [MIT License](LICENSE).
