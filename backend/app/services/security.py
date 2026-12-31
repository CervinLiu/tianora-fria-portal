"""鉴权基础工具 —— JWT（HS256）+ 口令哈希。

TCW-003：不引入第三方依赖，HS256 用标准库 `hmac` / `hashlib` 实现；
口令哈希用 `hashlib.pbkdf2_hmac`（sha256，16 字节随机盐，120000 轮）。

token payload：
    {
      "sub":   subject（user_id 或 admin username）
      "role":  "user" | "admin"
      "jti":   token 唯一 id（登出黑名单按 jti 判定）
      "iat":   签发时间（unix 秒）
      "exp":   过期时间（unix 秒）
    }
"""
import base64
import hashlib
import hmac
import json
import os
import time
from typing import Any

from app.config import get_settings

ALG = "HS256"
PBKDF2_ROUNDS = 120000
SALT_BYTES = 16


def _b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(text: str) -> bytes:
    pad = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + pad)


def new_jti() -> str:
    return _b64url(os.urandom(16))


def sign_token(subject: str, role: str) -> tuple:
    """签发 token，返回 (token, payload)。"""
    s = get_settings()
    now = int(time.time())
    payload = {
        "sub": str(subject),
        "role": role,
        "jti": new_jti(),
        "iat": now,
        "exp": now + s.AUTH_TOKEN_TTL_MINUTES * 60,
    }
    header = {"alg": ALG, "typ": "JWT"}
    head = _b64url(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    body = _b64url(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signing_input = ("%s.%s" % (head, body)).encode("ascii")
    sig = _b64url(hmac.new(s.AUTH_SECRET.encode("utf-8"), signing_input,
                           hashlib.sha256).digest())
    return "%s.%s.%s" % (head, body, sig), payload


def verify_token(token: str) -> dict | None:
    """严格校验签名与固定声明；任意畸形输入都返回 None。"""
    if not isinstance(token, str) or not token or len(token) > 8192 or token.count(".") != 2:
        return None
    try:
        head, body, sig = token.split(".")
        signing_input = ("%s.%s" % (head, body)).encode("ascii")
        expect = _b64url(hmac.new(get_settings().AUTH_SECRET.encode("utf-8"),
                                  signing_input, hashlib.sha256).digest())
        if not hmac.compare_digest(expect, sig):
            return None
        header = json.loads(_b64url_decode(head))
        payload = json.loads(_b64url_decode(body))
    except (ValueError, TypeError, UnicodeError, json.JSONDecodeError):
        return None
    if not isinstance(header, dict) or header.get("alg") != ALG or header.get("typ") != "JWT":
        return None
    if not isinstance(payload, dict):
        return None
    subject = payload.get("sub")
    role = payload.get("role")
    jti = payload.get("jti")
    issued_at = payload.get("iat")
    expires_at = payload.get("exp")
    now = int(time.time())
    if not isinstance(subject, str) or not subject or len(subject) > 256:
        return None
    if role not in ("user", "admin"):
        return None
    if not isinstance(jti, str) or len(jti) < 16 or len(jti) > 128:
        return None
    if type(issued_at) is not int or type(expires_at) is not int:
        return None
    if issued_at > now + 60 or expires_at <= now or expires_at <= issued_at:
        return None
    if expires_at - issued_at > get_settings().AUTH_TOKEN_TTL_MINUTES * 60:
        return None
    return payload


def hash_password(plain: str) -> str:
    salt = os.urandom(SALT_BYTES)
    dk = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"), salt, PBKDF2_ROUNDS)
    return "pbkdf2_sha256$%d$%s$%s" % (PBKDF2_ROUNDS, _b64url(salt), _b64url(dk))


def verify_password(plain: str, stored: str) -> bool:
    try:
        algo, rounds, salt, digest = stored.split("$")
        if algo != "pbkdf2_sha256":
            return False
        dk = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"),
                                 _b64url_decode(salt), int(rounds))
        return hmac.compare_digest(_b64url(dk), digest)
    except Exception:
        return False


def bearer_token(authorization: str | None) -> str:
    """从 `Authorization: Bearer <token>` 提取 token。"""
    if not authorization:
        return ""
    parts = authorization.split()
    return parts[1] if len(parts) == 2 and parts[0].lower() == "bearer" else ""


def payload_of(token: str) -> dict[str, Any]:
    return verify_token(token) or {}
