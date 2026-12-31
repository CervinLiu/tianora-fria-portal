"""账户接口 4 个（TCW-003）。

    POST /api/v1/auth/register   注册，email 唯一，重复 409
    POST /api/v1/auth/login      登录，失败 401，返回 JWT
    GET  /api/v1/auth/me         当前用户，无效 token 401
    POST /api/v1/auth/logout     登出，token jti 进黑名单
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.database import get_db
from app.models.schemas import (
    LoginRequest,
    LoginResponse,
    MeResponse,
    RegisterRequest,
    RegisterResponse,
    StatusResponse,
)
from app.models.tables import BLACKLIST_PREFIX, ConfigEntry, User
from app.services import security, store

router = APIRouter(tags=["auth"])


def _unauthorized(message: str = "Invalid email or password") -> HTTPException:
    return HTTPException(status_code=401, detail={
        "error": {"code": "UNAUTHORIZED", "message": message}})


@router.post("/auth/register", response_model=RegisterResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    email = str(payload.email or "").strip().lower()
    if not email or not str(payload.password or ""):
        raise HTTPException(status_code=422, detail={
            "error": {"code": "INVALID_INPUT",
                      "message": "email and password are required"}})

    if db.query(User).filter(User.email == email).first() is not None:
        raise HTTPException(status_code=409, detail={
            "error": {"code": "CONFLICT", "message": "Email already registered"}})

    user = User(email=email,
                password_hash=security.hash_password(str(payload.password)),
                full_name=str(payload.full_name or ""))
    db.add(user)
    db.commit()
    db.refresh(user)

    store.write_audit(db, "auth.register", "user", str(user.id), email,
                      actor="user:%d" % user.id)
    return RegisterResponse(user_id=user.id, email=user.email, status="ok")


@router.post("/auth/login", response_model=LoginResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    email = str(payload.email or "").strip().lower()
    user = db.query(User).filter(User.email == email).first()
    if user is None or not security.verify_password(str(payload.password or ""),
                                                    user.password_hash):
        raise _unauthorized()

    token, _ = security.sign_token(str(user.id), "user")
    store.write_audit(db, "auth.login", "user", str(user.id), email,
                      actor="user:%d" % user.id)
    return LoginResponse(token=token, user_id=user.id, email=user.email, status="ok")


@router.get("/auth/me", response_model=MeResponse)
def me(user: User = Depends(current_user)):
    return MeResponse(
        user_id=user.id, email=user.email, full_name=user.full_name,
        created_at=user.created_at.isoformat() if user.created_at else "")


@router.post("/auth/logout", response_model=StatusResponse)
def logout(request: Request, user: User = Depends(current_user),
           db: Session = Depends(get_db)):
    token = security.bearer_token(request.headers.get("Authorization"))
    payload = security.verify_token(token) or {}
    jti = str(payload.get("jti", ""))
    if jti:
        key = BLACKLIST_PREFIX + jti
        if db.query(ConfigEntry).filter(ConfigEntry.key == key).first() is None:
            db.add(ConfigEntry(key=key, value=str(payload.get("exp", ""))))
            db.commit()

    store.write_audit(db, "auth.logout", "user", str(user.id), jti,
                      actor="user:%d" % user.id)
    return StatusResponse(status="ok")
