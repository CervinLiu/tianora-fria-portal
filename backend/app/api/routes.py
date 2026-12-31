"""四个接口路由（Phase B · TCW-001 + TCW-002）。

    GET  /api/v1/health
    POST /api/v1/entry-exit
    POST /api/v1/applications
    GET  /api/v1/records/{tracking_number}
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_db
from app.models.schemas import (
    ApplicationRequest,
    EntryExitRequest,
    HealthResponse,
    RecordResponse,
    SubmitResponse,
)
from app.services import store

router = APIRouter()

ALLOWED_APPLICATION_TYPES = ("update", "application")


class NotFoundError(Exception):
    """受理记录不存在。"""

    def __init__(self, message: str):
        self.message = message


def _bad_request(message: str) -> HTTPException:
    return HTTPException(
        status_code=422,
        detail={"error": {"code": "INVALID_TYPE", "message": message}},
    )


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """服务健康检查。"""
    s = get_settings()
    return HealthResponse(status="ok", service=s.APP_NAME, version=s.APP_VERSION)


@router.post("/entry-exit", response_model=SubmitResponse)
def create_entry_exit(payload: EntryExitRequest,
                      db: Session = Depends(get_db)) -> SubmitResponse:
    """入境卡提交 → entry_exit_records。"""
    if str(payload.type) != "entry":
        raise _bad_request("type must be 'entry', got '%s'" % payload.type)

    tracking_number = store.create_entry_exit(db, payload)
    return SubmitResponse(tracking_number=tracking_number, status="ok")


@router.post("/applications", response_model=SubmitResponse)
def create_application(payload: ApplicationRequest,
                       db: Session = Depends(get_db)) -> SubmitResponse:
    """身份申请 / 身份更新提交 → applications（靠 type 区分）。"""
    kind = str(payload.type)
    if kind not in ALLOWED_APPLICATION_TYPES:
        raise _bad_request("type must be one of %s, got '%s'"
                           % (list(ALLOWED_APPLICATION_TYPES), kind))

    tracking_number = store.create_application(db, payload)
    return SubmitResponse(tracking_number=tracking_number, status="ok")


@router.get("/records/{tracking_number}", response_model=RecordResponse)
def read_record(tracking_number: str,
                db: Session = Depends(get_db)) -> RecordResponse:
    """使用不可预测的受理编号查询最少状态字段，不返回个人身份资料。"""
    record = store.find_record(db, tracking_number)
    if record is None:
        raise NotFoundError("Record not found")
    return RecordResponse(**record)
