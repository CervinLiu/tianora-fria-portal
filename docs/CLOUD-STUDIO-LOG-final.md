# Historical Cloud Studio Test Record (Redacted)

> **Archived historical note — not an active deployment or runbook.** This document replaces a detailed 2026-10-07 Cloud Studio log. The old workspace identifier, public host, tracking identifier, and request data have been removed. The old service is not an approved project deployment target; its current status is unknown.

The historical exercise reported that an earlier FastAPI/SQLite version started in a temporary Cloud Studio workspace and that a health check, one entry-card submission, and a record lookup returned responses. Those observations predate the current security hardening and must not be treated as a current runtime test or proof of production readiness.

The old request used synthetic placeholder fields and a low-entropy tracking number. The current backend generates high-entropy identifiers and restricts public lookup output. Do not reuse the old examples or connect the current frontend to an unreviewed API origin.

For current local setup, use the repository [README](../README.md). For the present security boundary and deployment gate, use [SECURITY.md](SECURITY.md) and [DEPLOY-final.md](DEPLOY-final.md).
