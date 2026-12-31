"""SQLite 连接与会话管理。"""
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import get_settings

settings = get_settings()

# data/ 目录自动建
DB_FILE = Path(settings.db_path)
DB_FILE.parent.mkdir(parents=True, exist_ok=True)

SQLALCHEMY_URL = "sqlite:///" + str(DB_FILE).replace("\\", "/")

engine = create_engine(
    SQLALCHEMY_URL,
    connect_args={"check_same_thread": False},
    future=True,
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False,
                            future=True)


class Base(DeclarativeBase):
    """所有 ORM 模型的基类。"""


def get_db():
    """FastAPI 依赖：每个请求一个会话。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """建表 + 首次种子签证类型（幂等）。"""
    from app.models.tables import VISA_TYPE_SEED, VisaType  # 局部导入避免循环

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        for code, name_en, name_zh_cn, name_zh_tw, name_ja in VISA_TYPE_SEED:
            exists = db.query(VisaType).filter(VisaType.code == code).first()
            if exists:
                continue
            db.add(VisaType(code=code, name_en=name_en, name_zh_cn=name_zh_cn,
                            name_zh_tw=name_zh_tw, name_ja=name_ja))
        db.commit()
    finally:
        db.close()
