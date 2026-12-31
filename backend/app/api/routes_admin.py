"""官员接口 24 个（TCW-003）。

会话 3：POST /admin/login · GET /admin/me · POST /admin/logout
列表 3：GET /admin/applications?status=pending · ?status=reviewed · /{tracking_number}
审核 3：POST /admin/applications/{id}/approve · /reject · /request-info
签发 2：POST /admin/issue/{tracking_number} · GET /admin/issue/{tracking_number}/pdf（501）
配置 7：visa-free × 3 · visa-types × 3 · PATCH /admin/config/dates
管理 6：announcements × 2 · faqs × 2 · GET /admin/logs · POST /admin/danger/clear

`/admin/*` 统一走 `current_admin` 依赖（role == admin，会话未吊销）。
"""
from datetime import datetime, timedelta

from fastapi import APIRouter, Body, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import current_admin
from app.config import get_settings
from app.database import get_db
from app.models.schemas import (
    AdminActionResponse,
    AdminApplicationItem,
    AdminApplicationList,
    AdminLoginRequest,
    AdminLoginResponse,
    AdminMeResponse,
    AnnouncementCreate,
    AnnouncementItem,
    AnnouncementList,
    AuditLogItem,
    AuditLogList,
    ClearResponse,
    ConfigDatesResponse,
    ConfigDatesUpdate,
    FaqCreate,
    FaqItem,
    FaqList,
    IssueResponse,
    StatusResponse,
    VisaFreeCreate,
    VisaFreeItem,
    VisaFreeList,
    VisaTypeCreate,
    VisaTypeItem,
    VisaTypeList,
)
from app.models.tables import (
    DATE_CONFIG_KEYS,
    AdminSession,
    Announcement,
    Application,
    ConfigEntry,
    EntryExitRecord,
    Faq,
    Permit,
    VisaFreeCountry,
    VisaType,
)
from app.services import numbering, security, store

router = APIRouter(tags=["admin"])

# 已审状态集合（?status=reviewed）
REVIEWED_STATUSES = ("approved", "rejected", "info_requested")

ACTION_STATUS = {
    "approve": "approved",
    "reject": "rejected",
    "request-info": "info_requested",
}


def _not_found(message: str) -> HTTPException:
    return HTTPException(status_code=404, detail={
        "error": {"code": "NOT_FOUND", "message": message}})


def _conflict(message: str) -> HTTPException:
    return HTTPException(status_code=409, detail={
        "error": {"code": "CONFLICT", "message": message}})


def _now() -> str:
    return datetime.utcnow().isoformat()


def _item(row: Application) -> AdminApplicationItem:
    return AdminApplicationItem(
        id=row.id,
        application_number=row.application_number,
        type=row.type,
        holder_name=row.holder_name,
        holder_passport_no=row.holder_passport_no,
        nationality=row.nationality,
        email=row.email,
        phone=row.phone,
        status=row.status,
        submitted_at=row.submitted_at,
        region=row.region,
        apply_type=row.apply_type,
        visa_subtype=row.visa_subtype,
        update_type=row.update_type,
        reason=row.reason,
        reviewed_at=row.reviewed_at,
        created_at=row.created_at.isoformat() if row.created_at else "",
    )


def _actor(admin: dict) -> str:
    return "admin:%s" % admin.get("username", "?")


# --------------------------------------------------------------------------
# 会话类 3 个
# --------------------------------------------------------------------------
@router.post("/admin/login", response_model=AdminLoginResponse)
def admin_login(payload: AdminLoginRequest, db: Session = Depends(get_db)):
    s = get_settings()
    username = str(payload.username or "").strip()
    if username != s.ADMIN_USERNAME or str(payload.password or "") != s.ADMIN_PASSWORD:
        raise HTTPException(status_code=401, detail={
            "error": {"code": "UNAUTHORIZED", "message": "Invalid username or password"}})

    token, claims = security.sign_token(username, "admin")
    db.add(AdminSession(username=username, role="admin",
                        token_jti=claims["jti"],
                        issued_at=_now(),
                        expires_at=str(claims["exp"])))
    db.commit()
    store.write_audit(db, "admin.login", "admin_session", claims["jti"], username,
                      actor=_actor({"username": username}))
    return AdminLoginResponse(token=token, username=username, role="admin", status="ok")


@router.get("/admin/me", response_model=AdminMeResponse)
def admin_me(admin: dict = Depends(current_admin), db: Session = Depends(get_db)):
    row = db.query(AdminSession).filter(
        AdminSession.token_jti == admin.get("jti", "")).first()
    return AdminMeResponse(username=admin.get("username", ""),
                           role=admin.get("role", "admin"),
                           login_at=row.issued_at if row else "")


@router.post("/admin/logout", response_model=StatusResponse)
def admin_logout(admin: dict = Depends(current_admin), db: Session = Depends(get_db)):
    row = db.query(AdminSession).filter(
        AdminSession.token_jti == admin.get("jti", "")).first()
    if row is not None:
        row.revoked = True
        db.commit()
    store.write_audit(db, "admin.logout", "admin_session", admin.get("jti", ""),
                      admin.get("username", ""), actor=_actor(admin))
    return StatusResponse(status="ok")


# --------------------------------------------------------------------------
# 待审 / 已审 / 详情 3 个
# --------------------------------------------------------------------------
@router.get("/admin/applications", response_model=AdminApplicationList)
def admin_applications(status: str = Query("pending"),
                       admin: dict = Depends(current_admin),
                       db: Session = Depends(get_db)):
    q = db.query(Application)
    if status == "pending":
        q = q.filter(Application.status == "pending")
    elif status == "reviewed":
        q = q.filter(Application.status.in_(REVIEWED_STATUSES))
    elif status != "all":
        q = q.filter(Application.status == status)

    rows = q.order_by(Application.id.desc()).all()
    return AdminApplicationList(items=[_item(r) for r in rows], total=len(rows))


@router.get("/admin/applications/{tracking_number}",
            response_model=AdminApplicationItem)
def admin_application_detail(tracking_number: str,
                             admin: dict = Depends(current_admin),
                             db: Session = Depends(get_db)):
    """`{tracking_number}` 既接受受理编号，也接受数字 id（后台「行查看」按 id 跳转）。"""
    key = tracking_number.strip()
    row = db.query(Application).filter(
        Application.application_number == key.upper()).first()
    if row is None and key.isdigit():
        row = db.query(Application).filter(Application.id == int(key)).first()
    if row is None:
        raise _not_found("Application not found: %s" % tracking_number)
    return _item(row)


# --------------------------------------------------------------------------
# 审核动作 3 个
# --------------------------------------------------------------------------
def _review(application_id: int, action: str, admin: dict, db: Session):
    row = db.query(Application).filter(Application.id == application_id).first()
    if row is None:
        raise _not_found("Application not found: id=%d" % application_id)

    row.status = ACTION_STATUS[action]
    row.reviewed_at = _now()
    db.commit()

    store.write_audit(db, "admin.application.%s" % action.replace("-", "_"),
                      "application", str(application_id), row.application_number,
                      actor=_actor(admin))
    return AdminActionResponse(id=row.id, application_number=row.application_number,
                               status=row.status, action=action)


@router.post("/admin/applications/{application_id}/approve",
             response_model=AdminActionResponse)
def approve(application_id: int, admin: dict = Depends(current_admin),
            db: Session = Depends(get_db)):
    return _review(application_id, "approve", admin, db)


@router.post("/admin/applications/{application_id}/reject",
             response_model=AdminActionResponse)
def reject(application_id: int, admin: dict = Depends(current_admin),
           db: Session = Depends(get_db)):
    return _review(application_id, "reject", admin, db)


@router.post("/admin/applications/{application_id}/request-info",
             response_model=AdminActionResponse)
def request_info(application_id: int, admin: dict = Depends(current_admin),
                 db: Session = Depends(get_db)):
    return _review(application_id, "request-info", admin, db)


# --------------------------------------------------------------------------
# 签发 2 个
# --------------------------------------------------------------------------
@router.post("/admin/issue/{tracking_number}", response_model=IssueResponse)
def issue(tracking_number: str, admin: dict = Depends(current_admin),
          db: Session = Depends(get_db)):
    number = tracking_number.strip().upper()
    row = db.query(Application).filter(
        Application.application_number == number).first()
    if row is None:
        raise _not_found("Application not found: %s" % number)

    permit_number = numbering.generate_number(db, "permit")
    issued = _now()
    valid_until = (datetime.utcnow() + timedelta(days=365)).strftime("%Y-%m-%d")

    db.add(Permit(permit_number=permit_number, holder_name=row.holder_name,
                  holder_passport_no=row.holder_passport_no,
                  permit_type="residence", issued_at=issued,
                  valid_until=valid_until, status="issued"))
    row.status = "issued"
    row.reviewed_at = issued
    db.commit()

    store.write_audit(db, "admin.issue", "permit", permit_number, number,
                      actor=_actor(admin))
    return IssueResponse(permit_number=permit_number, application_number=number,
                         status="issued", issued_at=issued, valid_until=valid_until)


@router.get("/admin/issue/{tracking_number}/pdf")
def issue_pdf(tracking_number: str, admin: dict = Depends(current_admin)):
    """PDF 生成占位（TCW-005 实现），当前固定 501。"""
    raise HTTPException(status_code=501, detail={
        "error": {"code": "NOT_IMPLEMENTED",
                  "message": "PDF generation is not implemented yet (TCW-005)"}})


# --------------------------------------------------------------------------
# 配置类 7 个
# --------------------------------------------------------------------------
@router.get("/admin/config/visa-free", response_model=VisaFreeList)
def visa_free_list(admin: dict = Depends(current_admin),
                   db: Session = Depends(get_db)):
    rows = db.query(VisaFreeCountry).order_by(VisaFreeCountry.id).all()
    items = [VisaFreeItem(code=r.code, name_en=r.name_en, name_zh_cn=r.name_zh_cn,
                          name_zh_tw=r.name_zh_tw, name_ja=r.name_ja,
                          created_at=r.created_at.isoformat() if r.created_at else "")
             for r in rows]
    return VisaFreeList(items=items, total=len(items))


@router.post("/admin/config/visa-free", response_model=VisaFreeItem)
def visa_free_add(payload: VisaFreeCreate, admin: dict = Depends(current_admin),
                  db: Session = Depends(get_db)):
    code = str(payload.code or "").strip().upper()
    if not code:
        raise HTTPException(status_code=422, detail={
            "error": {"code": "INVALID_INPUT", "message": "code is required"}})
    if db.query(VisaFreeCountry).filter(VisaFreeCountry.code == code).first():
        raise _conflict("Visa-free country already exists: %s" % code)

    row = VisaFreeCountry(code=code, name_en=str(payload.name_en or code),
                          name_zh_cn=str(payload.name_zh_cn or code),
                          name_zh_tw=str(payload.name_zh_tw or code),
                          name_ja=str(payload.name_ja or code))
    db.add(row)
    db.commit()
    db.refresh(row)

    store.write_audit(db, "admin.config.visa_free.add", "visa_free_country", code,
                      row.name_en, actor=_actor(admin))
    return VisaFreeItem(code=row.code, name_en=row.name_en,
                        name_zh_cn=row.name_zh_cn, name_zh_tw=row.name_zh_tw,
                        name_ja=row.name_ja,
                        created_at=row.created_at.isoformat() if row.created_at else "")


@router.delete("/admin/config/visa-free/{code}", response_model=StatusResponse)
def visa_free_delete(code: str, admin: dict = Depends(current_admin),
                     db: Session = Depends(get_db)):
    row = db.query(VisaFreeCountry).filter(
        VisaFreeCountry.code == code.strip().upper()).first()
    if row is None:
        raise _not_found("Visa-free country not found: %s" % code)
    db.delete(row)
    db.commit()
    store.write_audit(db, "admin.config.visa_free.delete", "visa_free_country",
                      code, "", actor=_actor(admin))
    return StatusResponse(status="ok")


@router.get("/admin/config/visa-types", response_model=VisaTypeList)
def visa_types_list(admin: dict = Depends(current_admin),
                    db: Session = Depends(get_db)):
    rows = db.query(VisaType).order_by(VisaType.id).all()
    items = [VisaTypeItem(code=r.code, name_en=r.name_en, name_zh_cn=r.name_zh_cn,
                          name_zh_tw=r.name_zh_tw, name_ja=r.name_ja,
                          is_active=bool(r.is_active)) for r in rows]
    return VisaTypeList(items=items, total=len(items))


@router.post("/admin/config/visa-types", response_model=VisaTypeItem)
def visa_types_add(payload: VisaTypeCreate, admin: dict = Depends(current_admin),
                   db: Session = Depends(get_db)):
    code = str(payload.code or "").strip().upper()
    if not code:
        raise HTTPException(status_code=422, detail={
            "error": {"code": "INVALID_INPUT", "message": "code is required"}})
    if db.query(VisaType).filter(VisaType.code == code).first():
        raise _conflict("Visa type already exists: %s" % code)

    row = VisaType(code=code, name_en=str(payload.name_en or code),
                   name_zh_cn=str(payload.name_zh_cn or code),
                   name_zh_tw=str(payload.name_zh_tw or code),
                   name_ja=str(payload.name_ja or code))
    db.add(row)
    db.commit()
    db.refresh(row)

    store.write_audit(db, "admin.config.visa_types.add", "visa_type", code,
                      row.name_en, actor=_actor(admin))
    return VisaTypeItem(code=row.code, name_en=row.name_en,
                        name_zh_cn=row.name_zh_cn, name_zh_tw=row.name_zh_tw,
                        name_ja=row.name_ja, is_active=bool(row.is_active))


@router.delete("/admin/config/visa-types/{code}", response_model=StatusResponse)
def visa_types_delete(code: str, admin: dict = Depends(current_admin),
                      db: Session = Depends(get_db)):
    row = db.query(VisaType).filter(VisaType.code == code.strip().upper()).first()
    if row is None:
        raise _not_found("Visa type not found: %s" % code)
    db.delete(row)
    db.commit()
    store.write_audit(db, "admin.config.visa_types.delete", "visa_type", code, "",
                      actor=_actor(admin))
    return StatusResponse(status="ok")


@router.patch("/admin/config/dates", response_model=ConfigDatesResponse)
def config_dates(payload: ConfigDatesUpdate, admin: dict = Depends(current_admin),
                 db: Session = Depends(get_db)):
    mapping = {"effective": "date.effective",
               "announcement": "date.announcement"}
    for field, key in mapping.items():
        value = getattr(payload, field, None)
        if value is None:
            continue
        row = db.query(ConfigEntry).filter(ConfigEntry.key == key).first()
        if row is None:
            row = ConfigEntry(key=key, value=str(value))
            db.add(row)
        else:
            row.value = str(value)
    db.commit()

    store.write_audit(db, "admin.config.dates.patch", "config", "dates",
                      "effective=%s announcement=%s"
                      % (payload.effective, payload.announcement), actor=_actor(admin))
    return _dates_response(db)


def _dates_response(db: Session) -> ConfigDatesResponse:
    values = {}
    for key in DATE_CONFIG_KEYS:
        row = db.query(ConfigEntry).filter(ConfigEntry.key == key).first()
        values[key] = row.value if row else ""
    return ConfigDatesResponse(effective=values.get("date.effective", ""),
                               announcement=values.get("date.announcement", ""),
                               updated_at=_now())


# --------------------------------------------------------------------------
# 管理类 6 个
# --------------------------------------------------------------------------
@router.get("/admin/announcements", response_model=AnnouncementList)
def announcements_list(admin: dict = Depends(current_admin),
                       db: Session = Depends(get_db)):
    rows = db.query(Announcement).order_by(Announcement.id.desc()).all()
    items = [AnnouncementItem(id=r.id, title=r.title, body=r.body, level=r.level,
                              published_at=r.published_at,
                              is_active=bool(r.is_active)) for r in rows]
    return AnnouncementList(items=items, total=len(items))


@router.post("/admin/announcements", response_model=AnnouncementItem)
def announcements_add(payload: AnnouncementCreate,
                      admin: dict = Depends(current_admin),
                      db: Session = Depends(get_db)):
    row = Announcement(title=str(payload.title or ""), body=str(payload.body or ""),
                       level=str(payload.level or "info"),
                       published_at=str(payload.published_at or "") or _now())
    db.add(row)
    db.commit()
    db.refresh(row)

    store.write_audit(db, "admin.announcement.add", "announcement", str(row.id),
                      row.title, actor=_actor(admin))
    return AnnouncementItem(id=row.id, title=row.title, body=row.body,
                            level=row.level, published_at=row.published_at,
                            is_active=bool(row.is_active))


@router.get("/admin/faqs", response_model=FaqList)
def faqs_list(admin: dict = Depends(current_admin), db: Session = Depends(get_db)):
    rows = db.query(Faq).order_by(Faq.id.desc()).all()
    items = [FaqItem(id=r.id, question=r.question, answer=r.answer,
                     category=r.category, is_active=bool(r.is_active)) for r in rows]
    return FaqList(items=items, total=len(items))


@router.post("/admin/faqs", response_model=FaqItem)
def faqs_add(payload: FaqCreate, admin: dict = Depends(current_admin),
             db: Session = Depends(get_db)):
    row = Faq(question=str(payload.question or ""), answer=str(payload.answer or ""),
              category=str(payload.category or "general"))
    db.add(row)
    db.commit()
    db.refresh(row)

    store.write_audit(db, "admin.faq.add", "faq", str(row.id), row.question,
                      actor=_actor(admin))
    return FaqItem(id=row.id, question=row.question, answer=row.answer,
                   category=row.category, is_active=bool(row.is_active))


@router.get("/admin/logs", response_model=AuditLogList)
def logs(action: str = Query(""), date: str = Query(""),
         admin: dict = Depends(current_admin), db: Session = Depends(get_db)):
    q = db.query(store.t.AuditLog)
    if action:
        q = q.filter(store.t.AuditLog.action == action)
    rows = q.order_by(store.t.AuditLog.id.desc()).limit(200).all()
    items = [AuditLogItem(id=r.id, actor=r.actor, action=r.action,
                          target_type=r.target_type, target_id=r.target_id,
                          detail=r.detail,
                          created_at=r.created_at.isoformat() if r.created_at else "")
             for r in rows]

    if date:
        # 前端传 "YYYY-MM-DD ~ YYYY-MM-DD"，按前缀粗筛（演示用）
        start = date.split("~")[0].strip()
        items = [i for i in items if i.created_at.startswith(start)]

    return AuditLogList(items=items, total=len(items))


@router.post("/admin/danger/clear", response_model=ClearResponse)
def danger_clear(confirmation: str = Body(..., embed=True),
                 admin: dict = Depends(current_admin),
                 db: Session = Depends(get_db)):
    if not get_settings().ALLOW_DANGEROUS_CLEAR:
        raise HTTPException(status_code=404, detail="Not found")
    if confirmation != "CLEAR_SYNTHETIC_DATA":
        raise HTTPException(status_code=400, detail="Explicit confirmation required")
    cleared = {}
    for name, model in (("applications", Application),
                        ("entry_exit_records", EntryExitRecord),
                        ("permits", Permit),
                        ("announcements", Announcement),
                        ("faqs", Faq),
                        ("visa_free_countries", VisaFreeCountry)):
        cleared[name] = db.query(model).delete()
    db.commit()

    store.write_audit(db, "admin.danger.clear", "database", "demo_data",
                      str(cleared), actor=_actor(admin))
    return ClearResponse(status="ok", cleared=cleared)
