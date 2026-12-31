# Project State — Current Snapshot

> **VIRTUAL / FICTIONAL.** This project is a technical/worldbuilding demo only.
> The detailed `*-final` documents below this file are historical records unless explicitly updated.
> Current security and deployment guidance: [`SECURITY.md`](SECURITY.md).

## Current state

- The repository contains 22 static HTML pages, vanilla JavaScript/CSS, four UI locales, and a FastAPI/SQLAlchemy backend with SQLite.
- The API currently has 31 method/path combinations (4 business, 4 account, 23 admin). Check route definitions and generated OpenAPI for exact current behavior.
- Security hardening requires explicit authentication configuration, rejects wildcard CORS, generates high-entropy application tracking numbers on the server, constrains public lookup output, uses session-scoped browser tokens, and removes browser-local account/record fallbacks.
- The process-local rate limiter is best-effort only. SQLite persistence, backup/restore, migrations, production operations, and account-to-application linkage remain incomplete.
- Formal visa/residence numbering and PDF issuance are not finalized. `TAP` values remain demo placeholders; the PDF endpoint returns `501`.
- No public GitHub repository has been created. No hosting target has been confirmed, and no website/API is deployed.
- The standard MIT License was selected, but the `LICENSE` file awaits confirmation of the exact copyright-holder notice.

## Historical documents

The remaining task, engineering, UI, admin, handoff, manifest, and cloud-test files record earlier project phases. They are not current runbooks and may contain superseded decisions. Use the current root [`README.md`](../README.md), [`SECURITY.md`](SECURITY.md), and code as authority.
