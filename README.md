# Aurum

Grill house ordering platform. Django (DRF + Channels) backend, React SPA frontend, Stripe checkout, real-time notifications.

Live demo: https://aurum-czbd.onrender.com

![Architecture](docs/architecture.svg)

Runs as a single container on one node. Data (SQLite database and uploaded media) lives in the `/data` volume.

## Development

```bash
cp .env.example .env        # set SECRET_KEY at minimum
uv sync
uv run python manage.py migrate
uv run python manage.py seed_menu
uv run python manage.py runserver

cd client
npm install
cp .env.example .env
npm run dev
```

Run tests with `make test`.

## Deploy

```bash
cp .env.example .env        # SECRET_KEY, STRIPE_*, ALLOWED_HOSTS, DJANGO_SUPERUSER_*
docker compose up -d --build
```

The app listens on port `8080`. Put a TLS reverse proxy in front and set `SECURE_SSL_REDIRECT=true`, `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
