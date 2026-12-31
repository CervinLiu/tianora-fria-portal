# Tianora FRIA API

> **VIRTUAL / FICTIONAL.** This API is for synthetic technical demonstrations only. Never submit real identity or personal data.

FastAPI + SQLAlchemy + SQLite. For the current project overview, local frontend instructions, security boundaries, and deployment status, see the repository [README](../README.md) and [security notes](../docs/SECURITY.md).

## Local startup

```bash
cd backend
python -m venv .venv
# Activate the virtual environment for your shell, then:
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and provide all required values before starting: `AUTH_SECRET` (at least 32 characters), `ADMIN_USERNAME`, and `ADMIN_PASSWORD` (at least 16 characters). Generate a secret with:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Never commit `.env` or a populated SQLite database. The example CORS configuration allows only the two local frontend origins on port `8099`. The backend accepts exact HTTP(S) origins only and rejects wildcards, credentials, paths, query strings, fragments, and malformed origins.

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 7860
```

- Health: `http://127.0.0.1:7860/api/v1/health`
- OpenAPI UI: `http://127.0.0.1:7860/docs`
- ReDoc: `http://127.0.0.1:7860/redoc`

The application creates its SQLite tables on startup. The default file is `backend/data/tianora.db`; database files are ignored by Git. A container filesystem is not persistent by default.

## API surface

The application currently exposes 31 method/path combinations: business submission and lookup, user authentication, and admin operations. The generated OpenAPI page (`/docs`) and route definitions under `app/api/` reflect the code. The `docs/API-final.md` document is a historical draft and contains superseded sections.

## Security boundary

Authentication configuration is mandatory; wildcard CORS is forbidden; tracking numbers are server-generated; public lookup uses high-entropy identifiers and a constrained response; browser tokens are session-scoped. Rate limiting is in-memory per process and is not a production control. User accounts are not linked to application records. This API is not suitable for real identity data or public production use.
