"""服务端编号生成。

受理/查询编号使用不可预测的随机值，不能由客户端选择；TAP 居留许可编号
格式仍属演示占位，沿用旧格式直至产品规格另行确认。
"""
import secrets
from datetime import datetime

from sqlalchemy.orm import Session

from app.config import get_settings
from app.models.tables import Application, EntryExitRecord, Permit

PREFIX = {
    "application": "TIA",
    "update": "TIA-UPDATE",
    "entry": "TIA-ENTRY",
    "permit": "TAP",
}


def number_exists(db: Session, value: str) -> bool:
    """编号在 applications / entry_exit_records / permits 中是否已存在。"""
    if db.query(Application).filter(Application.application_number == value).first():
        return True
    if db.query(EntryExitRecord).filter(EntryExitRecord.tracking_number == value).first():
        return True
    if db.query(Permit).filter(Permit.permit_number == value).first():
        return True
    return False


def _candidate(prefix: str) -> str:
    year = datetime.now().year
    # Keep the unfinished official permit-number mock format unchanged.
    if prefix == "TAP":
        return "{}-{}-{:06d}".format(prefix, year, secrets.randbelow(1_000_000))
    # 128 bits from the OS CSPRNG; case-insensitive hex is URL-safe and easy to read.
    return "{}-{}-{}".format(prefix, year, secrets.token_hex(16).upper())


def generate_number(db: Session, kind: str) -> str:
    """生成未占用的受理编号；kind ∈ application / update / entry / permit。"""
    prefix = PREFIX.get(kind)
    if not prefix:
        raise ValueError("unknown numbering kind: %s" % kind)

    max_retry = get_settings().NUMBERING_MAX_RETRY
    for _ in range(max_retry):
        candidate = _candidate(prefix)
        if not number_exists(db, candidate):
            return candidate

    raise RuntimeError("numbering failed after %d retries" % max_retry)
