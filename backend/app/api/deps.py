"""鉴权依赖（TCW-003）。

- 用户 token 与官员 token 分开管理：`role` 字段区分（user / admin）。
- `/admin/*` 统一走 `require_admin`。
- 单级权限：官员角色目前只有一级，role == "admin" 即放行（D-048）。
"""
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.tables import AdminSession, BLACKLIST_PREFIX, ConfigEntry, User
from app.services import security

bearer_scheme = HTTPBearer(auto_error=False)


def _unauthorized(message: str = "Invalid or expired token") -> HTTPException:
    return HTTPException(
        status_code=401,
        detail={"error": {"code": "UNAUTHORIZED", "message": message}},
        headers={"WWW-Authenticate": "Bearer"},
    )


def _is_blacklisted(db: Session, jti: str) -> bool:
    if not jti:
        return False
    row = db.query(ConfigEntry).filter(
        ConfigEntry.key == BLACKLIST_PREFIX + jti).first()
    return row is not None


def current_user(cred: HTTPAuthorizationCredentials = Depends(bearer_scheme),
                 db: Session = Depends(get_db)) -> User:
    """GET /api/v1/auth/me 等用户接口的依赖。"""
    if cred is None:
        raise _unauthorized("Missing bearer token")
    payload = security.verify_token(cred.credentials)
    if not payload or payload.get("role") != "user":
        raise _unauthorized()
    if _is_blacklisted(db, str(payload.get("jti", ""))):
        raise _unauthorized("Token has been revoked")

    try:
        user_id = int(payload["sub"])
    except (TypeError, ValueError):
        raise _unauthorized()
    if user_id <= 0:
        raise _unauthorized()
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise _unauthorized("User no longer exists")
    return user


def current_admin(cred: HTTPAuthorizationCredentials = Depends(bearer_scheme),
                  db: Session = Depends(get_db)) -> dict:
    """官员接口统一依赖：校验 role == admin 且会话未吊销。"""
    if cred is None:
        raise _unauthorized("Missing bearer token")
    payload = security.verify_token(cred.credentials)
    if not payload or payload.get("role") != "admin":
        raise _unauthorized()

    session = db.query(AdminSession).filter(
        AdminSession.token_jti == str(payload.get("jti", ""))).first()
    if (session is None or session.revoked or
            session.username != payload.get("sub") or session.role != "admin"):
        raise _unauthorized("Admin session has been revoked")

    return {"username": session.username, "role": session.role,
            "jti": session.token_jti}
