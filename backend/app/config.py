"""安全优先的配置：敏感部署值必须由环境变量或 .env 显式提供。"""
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/ 目录（app/ 的上级）
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    APP_NAME: str = "tianora-fria-api"
    APP_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api/v1"

    # SQLite 文件路径，相对路径以 backend/ 为基准
    DB_PATH: str = "data/tianora.db"

    # 本机开发允许来源；部署时必须显式设置为精确的前端 origin 列表
    CORS_ORIGINS: str = "http://localhost:8099,http://127.0.0.1:8099"

    # 编号唯一性重试上限
    NUMBERING_MAX_RETRY: int = 10

    # 没有默认值：缺失或过短时 Pydantic 会拒绝应用启动
    AUTH_SECRET: str = Field(min_length=32, max_length=1024)
    ADMIN_USERNAME: str = Field(min_length=1, max_length=128)
    ADMIN_PASSWORD: str = Field(min_length=16, max_length=256)

    # 危险演示数据清理端点必须由运维显式打开，默认关闭
    ALLOW_DANGEROUS_CLEAR: bool = False

    # token 有效期（分钟）
    AUTH_TOKEN_TTL_MINUTES: int = Field(default=720, ge=1, le=10080)

    @field_validator("CORS_ORIGINS")
    @classmethod
    def validate_cors_origins(cls, value: str) -> str:
        origins = [origin.strip() for origin in value.split(",")]
        if not origins or any(not origin for origin in origins):
            raise ValueError("CORS_ORIGINS must contain one or more explicit origins")
        for origin in origins:
            if "*" in origin or any(char.isspace() for char in origin):
                raise ValueError("CORS_ORIGINS does not allow wildcards or embedded whitespace")
            try:
                parsed = urlsplit(origin)
                # Accessing .port also validates its syntax and numeric range.
                parsed.port
            except ValueError as exc:
                raise ValueError("CORS_ORIGINS contains an invalid origin") from exc
            if (
                parsed.scheme not in {"http", "https"}
                or not parsed.hostname
                or not parsed.netloc
                or parsed.username is not None
                or parsed.password is not None
                or parsed.path
                or parsed.query
                or parsed.fragment
                or parsed.netloc.endswith(":")
            ):
                raise ValueError(
                    "CORS_ORIGINS entries must be exact HTTP(S) origins without credentials, paths, query, or fragment"
                )
        return ",".join(origins)

    @property
    def db_path(self) -> str:
        p = Path(self.DB_PATH)
        return str(p if p.is_absolute() else BASE_DIR / p)

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
