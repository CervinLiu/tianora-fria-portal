# Tianora FRIA Portal

**Foreign Resident Identity Administration Portal — Federal Republic of Tianora (Virtual)**  
**（虚拟）天安联邦共和国内政部出入境管理局——外国人境内身份管理网站**

![FromAlpha 工作室 Logo](docs/assets/fromalpha-logo.png)

A fictional-worldbuilding project and technical demo: a multilingual portal for fictional entry registration, identity updates, visa/residence applications, status lookup, and an officer-facing admin interface. It is not a government service and is not suitable for real identity data.

> **VIRTUAL / FICTIONAL — DO NOT ENTER REAL PERSONAL DATA.** All countries, institutions, forms, records, identifiers, seals, and workflows are fictional and have no legal effect. Do not enter real names, passport numbers, identity numbers, dates of birth, contact details, or upload real documents. The project has no production security, privacy, availability, or data-retention guarantee.

## Status

The public source repository is [CervinLiu/tianora-fria-portal](https://github.com/CervinLiu/tianora-fria-portal). GitHub Pages is not enabled, and this repository has no deployment workflow. Changes pushed here do not update a separately hosted site. The project is a demo, not a service for real applicants.

| Area | Current state |
|---|---|
| Frontend | 22 standalone HTML pages, native CSS/JavaScript, no frontend build step |
| Languages | English (default), Simplified Chinese, Traditional Chinese, Japanese |
| Backend | Python 3.11+, FastAPI, SQLAlchemy, SQLite |
| API | 31 method/path combinations (4 public business, 4 account, 23 admin) |
| Database | 12 SQLite tables; created on startup; no database migrations or production backup setup |
| PDF issuance | Not implemented; the admin PDF endpoint returns `501` |
| Application/account relationship | Not implemented; the account page does not claim applications as user-owned |
| Deployment | No deployment workflow; GitHub Pages is not enabled |

Counts are repository observations, not a production-readiness claim. See [Security and Deployment Notes](docs/SECURITY.md) for current controls and limitations. The older `*-final` documents are historical project records; where they conflict with code or `docs/SECURITY.md`, they are not current instructions.

## Project credits

- Developer: Cervin Liu
- Iteration date: 2026-10-15
- Public release date: 2027-01-01
- Part of the code was written using DSH Go 2.3.3 (DeepSeek Harness 0.3.0-rc.2) with DeepSeek V4.1 Flash 1217; reviewed by ButterflyEffect Manus 2.0 v26.21.1.

## Features

- Fictional entry-card, identity-update, and application forms.
- Status lookup using server-issued high-entropy tracking numbers. The browser does not fall back to local or mock records; a missing record and an unavailable API are shown separately.
- User registration, login, and account profile endpoints.
- Officer sign-in, review queues, review actions, and demo configuration endpoints.
- English, Simplified Chinese, Traditional Chinese, and Japanese UI text.

Formal visa/residence document numbering is not finalized. Existing `TAP` values and mock records are demonstration placeholders only.

## Technology and Layout

- **Frontend:** HTML, CSS, vanilla JavaScript; multi-page static site.
- **Backend:** FastAPI, SQLAlchemy, Pydantic Settings.
- **Database:** SQLite. PostgreSQL migration is not included.
- **Container:** `backend/Dockerfile`; listens on port `7860`.

```text
frontend/            Static pages, styles, API client, and translations
backend/             FastAPI app, SQLAlchemy models, SQLite configuration
  app/
  data/               Runtime database directory; database files are ignored by Git
  .env.example        Placeholder configuration only
  Dockerfile
  requirements.txt        Runtime dependencies
  requirements-dev.txt    Test dependencies
docs/                 Product and historical project documents
README.md
```

## Local Development

Use synthetic data only. Python 3.11 or a compatible newer version is recommended.

### 1. Configure and start the API

```bash
cd backend
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
```

Edit `backend/.env` before starting. Set a unique `AUTH_SECRET` (at least 32 characters), `ADMIN_USERNAME`, and a strong `ADMIN_PASSWORD` (at least 16 characters). Example secret generation:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Never commit `.env`, credentials, or a populated database. Start the API from `backend/`:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 7860
```

API health check: `http://127.0.0.1:7860/api/v1/health`  
Interactive API docs: `http://127.0.0.1:7860/docs`

The example CORS allowlist permits the local frontend origins on port `8099`. Keep it explicit. Only exact HTTP(S) origins are accepted; wildcards, paths, credentials, query strings, and fragments are rejected.

### 2. Start the static frontend

In a second terminal:

```bash
cd frontend
python -m http.server 8099
```

Open `http://127.0.0.1:8099/`. `frontend/js/config.js` intentionally uses a code-configured API origin and defaults to `http://127.0.0.1:7860`. For local use this is already suitable; before any real deployment, set it only to the reviewed HTTPS API origin and configure the backend CORS allowlist to the exact frontend origin. URL parameters and browser storage cannot override the API origin.

### Docker

Build and run only after supplying deployment-specific secrets and storage configuration. The SQLite database resides in the container filesystem unless a persistent volume is mounted; container replacement may erase it. The project does not currently provide production volume, migration, backup, restore, or monitoring configuration.

## Security Notes

Security hardening is intended to reduce demo risks, not to make this a production identity system. Current controls include required explicit authentication configuration, validation of exact HTTP(S) CORS origins (no wildcards, paths, credentials, query, or fragment), server-generated 128-bit random tracking suffixes, strict tracking-number validation, limited public lookup fields, session-scoped browser tokens, removal of the old local authentication/data fallback, and a disabled-by-default destructive demo-data endpoint.

Important remaining limitations:

- Rate limiting is process-local and in-memory; it is best-effort and does not coordinate across workers or restarts. Use hosting-provider or reverse-proxy limits for any public demo.
- SQLite is the only configured database. No production migrations, backups, retention controls, or disaster recovery are supplied.
- Accounts are not associated with application records; “My Account” does not list applications.
- The demo accepts sensitive-looking form fields by design; do not submit real data. Avoid exposing it to the public until an exact hosting target and operational protections have been reviewed.
- `sessionStorage` reduces persistence compared with `localStorage`, but does not protect against same-origin script compromise or malicious browser extensions.

See [`docs/SECURITY.md`](docs/SECURITY.md) for the current security boundary and pre-deployment checklist.

## Tests

Install development and test dependencies from the repository root:

```bash
python -m pip install -r backend/requirements-dev.txt
python -m pytest -q backend/tests
```

The development requirements include the runtime requirements, `pytest`, and `httpx` for FastAPI's test client. Frontend JavaScript syntax, four-locale key parity, and sensitive-data scans should also be checked before release.

## Project Documents

- [Security and deployment notes](docs/SECURITY.md) — current controls, limitations, and release gate.
- [Disclaimer](docs/DISCLAIMER-final.md) — fictional-project notice.
- [API draft](docs/API-final.md) — historical interface notes; current behavior is authoritative in the application code and generated `/docs`.
- [Database notes](docs/DATABASE-final.md) — historical schema description; verify against `backend/app/models/tables.py`.
- `docs/PROJECT_STATE-final.md`, `docs/ENGINEERING-LOG-final.md`, and other `*-final` files are historical snapshots, not current operational runbooks.

## License

This project is licensed under the **MITNC-1.0 (MIT + NO CLAUDE)** license; see [`LICENSE`](LICENSE). It grants MIT-style rights to everyone except Anthropic PBC and its affiliates, and forbids using this code to train, fine-tune, evaluate, or distill Claude. The copyright attribution is FromAlpha, 2026–2027. The site footer displays `Copyright © FromAlpha, {year} All Rights Reserved.` and updates the year dynamically.
