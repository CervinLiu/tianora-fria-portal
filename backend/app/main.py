"""Tianora FRIA API — VIRTUAL / FICTIONAL

FastAPI 入口。敏感配置缺失或不安全时应用会拒绝启动。
"""
from collections import defaultdict, deque
from contextlib import asynccontextmanager
from time import monotonic

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes import NotFoundError, router
from app.api.routes_admin import router as admin_router
from app.api.routes_auth import router as auth_router
from app.config import get_settings
from app.database import init_db

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Tianora FRIA Portal API — VIRTUAL / FICTIONAL, demo only.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

# Best-effort single-process protection for this demo. Production deployments
# should also configure provider/reverse-proxy rate limits and shared counters.
_RATE_BUCKETS = defaultdict(deque)
_RATE_RULES = (
    ("/api/v1/records/", 12),
    ("/api/v1/auth/login", 10),
    ("/api/v1/auth/register", 5),
    ("/api/v1/admin/login", 6),
    ("/api/v1/applications", 10),
    ("/api/v1/entry-exit", 10),
)
_RATE_WINDOW_SECONDS = 60


@app.middleware("http")
async def public_endpoint_rate_limit(request: Request, call_next):
    path = request.url.path
    limit = next((n for prefix, n in _RATE_RULES if path.startswith(prefix)), None)
    if limit is not None:
        host = request.client.host if request.client else "unknown"
        key = (host, next(prefix for prefix, _ in _RATE_RULES if path.startswith(prefix)))
        now = monotonic()
        bucket = _RATE_BUCKETS[key]
        while bucket and now - bucket[0] >= _RATE_WINDOW_SECONDS:
            bucket.popleft()
        if len(bucket) >= limit:
            return JSONResponse(
                status_code=429,
                headers={"Retry-After": str(_RATE_WINDOW_SECONDS)},
                content={"error": {"code": "RATE_LIMITED", "message": "Too many requests"}},
            )
        bucket.append(now)
    return await call_next(request)


app.include_router(router, prefix=settings.API_PREFIX)
app.include_router(auth_router, prefix=settings.API_PREFIX)
app.include_router(admin_router, prefix=settings.API_PREFIX)


@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError):
    return JSONResponse(
        status_code=404,
        content={"error": {"code": "NOT_FOUND", "message": exc.message}},
    )
