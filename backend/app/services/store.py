"""数据库操作：写入申请 / 出入境记录，联合查询受理记录。"""
import json
from datetime import datetime

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models import tables as t
from app.models.schemas import dumps
from app.services.numbering import generate_number, number_exists

DEFAULT_STATUS = "pending"


def _now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


def _text(value) -> str:
    return "" if value is None else str(value)


def write_audit(db: Session, action: str, target_type: str, target_id: str,
                detail: str = "", actor: str = "anonymous") -> None:
    """写审计日志。TCW-003：官员写操作统一传入 actor（如 `admin:admin`）。"""
    db.add(t.AuditLog(actor=actor, action=action,
                      target_type=target_type, target_id=target_id,
                      detail=detail))
    db.commit()


def _resolve_number(db: Session, provided, kind: str) -> str:
    """正式受理编号只由服务端生成；忽略兼容旧前端传来的值。"""
    return generate_number(db, kind)


# --------------------------------------------------------------------------
# 写入
# --------------------------------------------------------------------------
def create_entry_exit(db: Session, payload) -> str:
    """POST /api/v1/entry-exit → entry_exit_records。"""
    data = payload.data.model_dump()
    submitted_at = _text(payload.submitted_at) or _now_iso()
    tracking = _resolve_number(db, payload.tracking_number, "entry")

    row = t.EntryExitRecord(
        tracking_number=tracking,
        holder_name=_text(payload.holder_name) or _text(data.get("fName")),
        passport_no=_text(data.get("fPassport")),
        nationality=_text(data.get("fNationality")),
        date_of_birth=_text(data.get("fDob")),
        arrival_airport=_text(data.get("fArrival")),
        departure_airport=_text(data.get("fDeparture")),
        flight_no=_text(data.get("fFlight")),
        phone=_text(data.get("fPhone")),
        email=_text(data.get("fEmail")),
        travel_region=_text(data.get("fTravelRegion")),
        address_in_country=_text(data.get("fAddress")),
        submitted_at=submitted_at,
        payload_json=dumps(data),
    )
    db.add(row)
    db.commit()
    db.refresh(row)

    write_audit(db, "entry_exit.create", "entry_exit_record", tracking,
                "holder=%s" % row.holder_name)
    return tracking


def create_application(db: Session, payload) -> str:
    """POST /api/v1/applications → applications（type = update | application）。"""
    data = payload.data.model_dump()
    kind = _text(payload.type).strip()
    submitted_at = _text(payload.submitted_at) or _now_iso()
    tracking = _resolve_number(db, payload.tracking_number, kind)

    row = t.Application(
        application_number=tracking,
        type=kind,
        holder_name=_text(payload.holder_name),
        holder_passport_no=_text(data.get("passport_no")),
        status=DEFAULT_STATUS,
        submitted_at=submitted_at,
        apply_type=_text(data.get("apply_type")),
        visa_subtype=_text(data.get("visa_subtype")),
        update_type=_text(data.get("update_type")),
        region=_text(data.get("region")),
        reason=_text(data.get("reason")),
        visa_number=_text(data.get("visa_number")),
        nationality=_text(data.get("nationality")),
        date_of_birth=_text(data.get("date_of_birth")),
        email=_text(data.get("email")),
        phone=_text(data.get("phone")),
        address_in_country=_text(data.get("address")),
        payload_json=dumps(data),
    )
    db.add(row)
    db.commit()
    db.refresh(row)

    write_audit(db, "application.create", "application", tracking,
                "type=%s status=%s" % (kind, row.status))
    return tracking


# --------------------------------------------------------------------------
# 查询
# --------------------------------------------------------------------------
def _visa_item(db: Session, visa_number: str, status: str):
    """由签证编号推导 visas[] 条目（类型名查 visa_types）。"""
    if not visa_number:
        return None

    code = ""
    parts = visa_number.split("-")
    if len(parts) >= 2 and parts[0].upper() == "TASV":
        code = parts[1]

    visa_type = ""
    if code:
        row = db.query(t.VisaType).filter(t.VisaType.code == code).first()
        visa_type = row.name_en if row else code

    return {
        "visa_number": visa_number,
        "visa_type": visa_type,
        "valid_until": "",
        "status": status or DEFAULT_STATUS,
    }


def _app_item(row: t.Application) -> dict:
    return {
        "application_number": row.application_number,
        "type": row.type,
        "status": row.status,
        "submitted_at": row.submitted_at,
    }


def _permit_item(row: t.Permit) -> dict:
    return {
        "permit_number": row.permit_number,
        "issued_at": row.issued_at,
        "status": row.status,
    }


def find_record(db: Session, tracking_number: str):
    """按高熵受理编号查找，只返回最少状态信息，不聚合身份记录。"""
    key = _text(tracking_number).strip().upper()
    import re
    if not re.fullmatch(r"TIA(?:-(?:UPDATE|ENTRY))?-\d{4}-[0-9A-F]{32}", key):
        return None

    application = db.query(t.Application).filter(
        t.Application.application_number == key).first()
    entry = db.query(t.EntryExitRecord).filter(
        t.EntryExitRecord.tracking_number == key).first()

    if not (application or entry):
        return None

    if application:
        record_type = application.type
        submitted_at = application.submitted_at
        status = application.status
    else:
        record_type = "entry"
        submitted_at = entry.submitted_at
        status = DEFAULT_STATUS

    # Do not store the bearer-like tracking number in audit logs.
    write_audit(db, "record.read", "record", "redacted", "lookup")

    return {
        "tracking_number": key,
        "type": record_type,
        "submitted_at": submitted_at,
        "status": status,
    }


def table_names(db: Session) -> list:
    """返回已建表名（供健康检查 / 调试）。"""
    rows = db.execute(
        text("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    ).fetchall()
    return [r[0] for r in rows]


def load_payload(row) -> dict:
    """解析 payload_json。"""
    try:
        return json.loads(row.payload_json or "{}")
    except Exception:
        return {}
