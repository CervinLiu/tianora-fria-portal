"""Pydantic 请求 / 响应模型。

字段名逐字对齐 docs/API.md §3：请求体沿用前端 payload 的真实键名
（如 `data.fPassport`、`data.tTripStart`），响应体沿用 query.html 消费的键名。
未在表中列出的控件键通过 `extra="allow"` 透传并存进 payload_json。
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field


class _Permissive(BaseModel):
    """允许透传未在契约中列出的字段。"""

    model_config = ConfigDict(extra="allow")


# --------------------------------------------------------------------------
# 请求体
# --------------------------------------------------------------------------
class EntryExitData(_Permissive):
    """API.md §3.1 —— 键名沿用入境卡控件 id。"""

    fPassport: Optional[str] = None
    fName: Optional[str] = None
    fNationality: Optional[str] = None
    fDob: Optional[str] = None
    fArrival: Optional[str] = None
    fDeparture: Optional[str] = None
    fFlight: Optional[str] = None
    fPhone: Optional[str] = None
    fEmail: Optional[str] = None
    fTravelRegion: Optional[str] = None
    fAddress: Optional[str] = None


class EntryExitRequest(_Permissive):
    """POST /api/v1/entry-exit"""

    tracking_number: Optional[str] = None
    type: str = "entry"
    holder_name: Optional[str] = None
    submitted_at: Optional[str] = None
    data: EntryExitData = Field(default_factory=EntryExitData)


class ApplicationData(_Permissive):
    """API.md §3.2 / §3.3 —— 更新与申请共用，按 type 分支取值。"""

    # 更新（type=update）
    visa_number: Optional[str] = None
    update_type: Optional[str] = None
    reason: Optional[str] = None
    extra: Optional[str] = None

    # 申请（type=application）
    apply_type: Optional[str] = None
    visa_subtype: Optional[str] = None

    # 公共
    passport_no: Optional[str] = None
    nationality: Optional[str] = None
    date_of_birth: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    region: Optional[str] = None

    # 旅游分支（tourist）
    tTripStart: Optional[str] = None
    tTripEnd: Optional[str] = None
    tAccommodation: Optional[str] = None
    tFunds: Optional[str] = None

    # 永居分支（pr）
    pYears: Optional[str] = None
    pTax: Optional[str] = None
    pCriminal: Optional[str] = None

    # 其他分支 —— 工作（work）
    owEmployer: Optional[str] = None
    owPosition: Optional[str] = None
    owPeriod: Optional[str] = None

    # 其他分支 —— 留学（study）
    osSchool: Optional[str] = None
    osMajor: Optional[str] = None
    osDuration: Optional[str] = None

    # 其他分支 —— 商务（business）
    obInviter: Optional[str] = None
    obPurpose: Optional[str] = None
    obStayDays: Optional[str] = None

    # 其他分支 —— 探亲（family）
    ofHostName: Optional[str] = None
    ofRelationship: Optional[str] = None
    ofHostVisa: Optional[str] = None


class ApplicationRequest(_Permissive):
    """POST /api/v1/applications"""

    tracking_number: Optional[str] = None
    type: str = Field(default="application", description="update | application")
    holder_name: Optional[str] = None
    submitted_at: Optional[str] = None
    data: ApplicationData = Field(default_factory=ApplicationData)


# --------------------------------------------------------------------------
# 响应体
# --------------------------------------------------------------------------
class HealthResponse(BaseModel):
    status: str = "ok"
    service: str
    version: str


class SubmitResponse(BaseModel):
    tracking_number: str
    status: str = "ok"


class VisaItem(BaseModel):
    visa_number: str = ""
    visa_type: str = ""
    valid_until: str = ""
    status: str = ""


class PermitItem(BaseModel):
    permit_number: str = ""
    issued_at: str = ""
    status: str = ""


class ApplicationItem(BaseModel):
    application_number: str = ""
    type: str = ""
    status: str = ""
    submitted_at: str = ""


class RecordResponse(BaseModel):
    """GET /api/v1/records/{tracking_number}"""

    tracking_number: str
    type: str = ""
    submitted_at: str = ""
    status: str = "pending"


# --------------------------------------------------------------------------
# TCW-003 · 账户接口（4 个）
# --------------------------------------------------------------------------
class RegisterRequest(_Permissive):
    """POST /api/v1/auth/register"""

    email: str
    password: str = Field(min_length=12, max_length=256)
    full_name: Optional[str] = None


class RegisterResponse(BaseModel):
    user_id: int
    email: str
    status: str = "ok"


class LoginRequest(_Permissive):
    """POST /api/v1/auth/login"""

    email: str
    password: str = Field(min_length=1, max_length=256)


class LoginResponse(BaseModel):
    token: str
    user_id: int
    email: str
    status: str = "ok"


class MeResponse(BaseModel):
    """GET /api/v1/auth/me"""

    user_id: int
    email: str
    full_name: str = ""
    created_at: str = ""


class StatusResponse(BaseModel):
    status: str = "ok"


# --------------------------------------------------------------------------
# TCW-003 · 官员接口（24 个）
# --------------------------------------------------------------------------
class AdminLoginRequest(_Permissive):
    username: str = Field(min_length=1, max_length=128)
    password: str = Field(min_length=1, max_length=256)


class AdminLoginResponse(BaseModel):
    token: str
    username: str
    role: str = "admin"
    status: str = "ok"


class AdminMeResponse(BaseModel):
    username: str
    role: str = "admin"
    login_at: str = ""


class AdminApplicationItem(BaseModel):
    """后台列表 / 详情共用的申请条目。"""

    id: int = 0
    application_number: str = ""
    type: str = ""
    holder_name: str = ""
    holder_passport_no: str = ""
    nationality: str = ""
    email: str = ""
    phone: str = ""
    status: str = ""
    submitted_at: str = ""
    region: str = ""
    apply_type: str = ""
    visa_subtype: str = ""
    update_type: str = ""
    reason: str = ""
    reviewed_at: str = ""
    created_at: str = ""


class AdminApplicationList(BaseModel):
    items: list[AdminApplicationItem] = Field(default_factory=list)
    total: int = 0


class AdminActionResponse(BaseModel):
    id: int = 0
    application_number: str = ""
    status: str = ""
    action: str = ""


class IssueResponse(BaseModel):
    permit_number: str = ""
    application_number: str = ""
    status: str = ""
    issued_at: str = ""
    valid_until: str = ""


class VisaFreeItem(BaseModel):
    code: str = ""
    name_en: str = ""
    name_zh_cn: str = ""
    name_zh_tw: str = ""
    name_ja: str = ""
    created_at: str = ""


class VisaFreeList(BaseModel):
    items: list[VisaFreeItem] = Field(default_factory=list)
    total: int = 0


class VisaFreeCreate(_Permissive):
    code: str
    name_en: Optional[str] = None
    name_zh_cn: Optional[str] = None
    name_zh_tw: Optional[str] = None
    name_ja: Optional[str] = None


class VisaTypeItem(BaseModel):
    code: str = ""
    name_en: str = ""
    name_zh_cn: str = ""
    name_zh_tw: str = ""
    name_ja: str = ""
    is_active: bool = True


class VisaTypeList(BaseModel):
    items: list[VisaTypeItem] = Field(default_factory=list)
    total: int = 0


class VisaTypeCreate(_Permissive):
    code: str
    name_en: Optional[str] = None
    name_zh_cn: Optional[str] = None
    name_zh_tw: Optional[str] = None
    name_ja: Optional[str] = None


class ConfigDatesUpdate(_Permissive):
    """PATCH /api/v1/admin/config/dates —— 键名与前端 cfgEffective / cfgAnnouncement 对应。"""

    effective: Optional[str] = None
    announcement: Optional[str] = None


class ConfigDatesResponse(BaseModel):
    effective: str = ""
    announcement: str = ""
    updated_at: str = ""


class AnnouncementItem(BaseModel):
    id: int = 0
    title: str = ""
    body: str = ""
    level: str = "info"
    published_at: str = ""
    is_active: bool = True


class AnnouncementList(BaseModel):
    items: list[AnnouncementItem] = Field(default_factory=list)
    total: int = 0


class AnnouncementCreate(_Permissive):
    title: str = ""
    body: str = ""
    level: Optional[str] = "info"
    published_at: Optional[str] = None


class FaqItem(BaseModel):
    id: int = 0
    question: str = ""
    answer: str = ""
    category: str = "general"
    is_active: bool = True


class FaqList(BaseModel):
    items: list[FaqItem] = Field(default_factory=list)
    total: int = 0


class FaqCreate(_Permissive):
    question: str = ""
    answer: str = ""
    category: Optional[str] = "general"


class AuditLogItem(BaseModel):
    id: int = 0
    actor: str = ""
    action: str = ""
    target_type: str = ""
    target_id: str = ""
    detail: str = ""
    created_at: str = ""


class AuditLogList(BaseModel):
    items: list[AuditLogItem] = Field(default_factory=list)
    total: int = 0


class ClearResponse(BaseModel):
    status: str = "ok"
    cleared: dict = Field(default_factory=dict)


class ErrorDetail(BaseModel):
    code: str
    message: str


class ErrorResponse(BaseModel):
    error: ErrorDetail


def dumps(data: Any) -> str:
    """payload_json 序列化（失败时降级为空对象）。"""
    import json

    try:
        return json.dumps(data, ensure_ascii=False, default=str)
    except Exception:
        return "{}"
