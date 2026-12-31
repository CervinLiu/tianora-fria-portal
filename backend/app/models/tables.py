"""SQLAlchemy 表定义（8 张表，SQLite）。

字段命名对齐 docs/API.md §3 的「建议后端 schema 字段」列。
"""
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def _utcnow() -> datetime:
    return datetime.utcnow()


class User(Base):
    """用户（账户）—— TCW 后续接入用户接口时使用。"""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True,
                                      index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False,
                                               default="")
    full_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class Profile(Base):
    """外国人虚拟档案。"""
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"),
                                                nullable=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    nationality: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    passport_no: Mapped[str] = mapped_column(String(64), nullable=False, default="",
                                             unique=True, index=True)
    date_of_birth: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    email: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    phone: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    address_in_country: Mapped[str] = mapped_column(Text, nullable=False, default="")
    region: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class VisaType(Base):
    """签证 / 居留类型（类型码 V / B / F / W / S / R）。"""
    __tablename__ = "visa_types"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(8), nullable=False, unique=True,
                                      index=True)
    name_en: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_zh_cn: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_zh_tw: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_ja: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


# 类型码种子：(code, en, zh-CN, zh-TW, ja)，取自 docs/API.md §1 类型码裁定
VISA_TYPE_SEED = [
    ("V", "Tourist Visa", "旅游签证", "旅遊簽證", "観光ビザ"),
    ("B", "Business Visa", "商务签证", "商務簽證", "商用ビザ"),
    ("F", "Family Visit Visa", "探亲签证", "探親簽證", "家族訪問ビザ"),
    ("W", "Work Visa", "工作签证", "工作簽證", "就労ビザ"),
    ("S", "Student Visa", "留学签证", "留學簽證", "留学ビザ"),
    ("R", "Permanent Residence", "永久居留", "永久居留", "永住"),
]


class Application(Base):
    """申请（type = update | application）。"""
    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    application_number: Mapped[str] = mapped_column(String(64), nullable=False,
                                                    unique=True, index=True)
    type: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    holder_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    holder_passport_no: Mapped[str] = mapped_column(String(64), nullable=False,
                                                    default="")
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending",
                                        index=True)
    # TCW-003：审核完成时间（approve / reject / request-info 时写入）
    reviewed_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")

    # —— 公共归一化字段（对齐 API.md 第三列命名） ——
    submitted_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    apply_type: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    visa_subtype: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    update_type: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    region: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    reason: Mapped[str] = mapped_column(Text, nullable=False, default="")
    visa_number: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    nationality: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    date_of_birth: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    email: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    phone: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    address_in_country: Mapped[str] = mapped_column(Text, nullable=False, default="")

    # 按类型分支的其余字段（tTripStart / pYears / ow* / os* / ob* / of*）原样留存
    payload_json: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class Permit(Base):
    """居留许可。"""
    __tablename__ = "permits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    permit_number: Mapped[str] = mapped_column(String(64), nullable=False,
                                               unique=True, index=True)
    holder_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    holder_passport_no: Mapped[str] = mapped_column(String(64), nullable=False,
                                                    default="")
    permit_type: Mapped[str] = mapped_column(String(32), nullable=False,
                                             default="residence")
    issued_at: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    valid_until: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class EntryExitRecord(Base):
    """出入境记录（入境卡）。"""
    __tablename__ = "entry_exit_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tracking_number: Mapped[str] = mapped_column(String(64), nullable=False,
                                                 unique=True, index=True)
    holder_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    passport_no: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    nationality: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    date_of_birth: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    arrival_airport: Mapped[str] = mapped_column(String(128), nullable=False,
                                                 default="")
    departure_airport: Mapped[str] = mapped_column(String(128), nullable=False,
                                                   default="")
    flight_no: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    phone: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    email: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    travel_region: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    address_in_country: Mapped[str] = mapped_column(Text, nullable=False, default="")
    submitted_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    payload_json: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class Announcement(Base):
    """公告。"""
    __tablename__ = "announcements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    body: Mapped[str] = mapped_column(Text, nullable=False, default="")
    level: Mapped[str] = mapped_column(String(32), nullable=False, default="info")
    published_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class AdminSession(Base):
    """官员会话（TCW-003）—— 记录官员 token，登出即置 revoked。"""

    __tablename__ = "admin_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    role: Mapped[str] = mapped_column(String(32), nullable=False, default="admin")
    token_jti: Mapped[str] = mapped_column(String(64), nullable=False, unique=True,
                                           index=True)
    issued_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    expires_at: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    revoked: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class VisaFreeCountry(Base):
    """免签国（TCW-003 · admin-config 维护）。"""

    __tablename__ = "visa_free_countries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(16), nullable=False, unique=True,
                                      index=True)
    name_en: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_zh_cn: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_zh_tw: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    name_ja: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class ConfigEntry(Base):
    """系统配置键值对（TCW-003）。

    key 取值：`date.effective` / `date.announcement`（日期设置），
    以及用户登出黑名单 `blacklist:{jti}`（value 存过期时间 unix 秒）。
    """

    __tablename__ = "config"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    key: Mapped[str] = mapped_column(String(128), nullable=False, unique=True,
                                     index=True)
    value: Mapped[str] = mapped_column(Text, nullable=False, default="")
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow,
                                                 onupdate=_utcnow)


class Faq(Base):
    """FAQ（TCW-003 · admin-manage 维护）。"""

    __tablename__ = "faqs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    question: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    answer: Mapped[str] = mapped_column(Text, nullable=False, default="")
    category: Mapped[str] = mapped_column(String(64), nullable=False, default="general")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


class AuditLog(Base):
    """审计日志。"""
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    actor: Mapped[str] = mapped_column(String(64), nullable=False,
                                       default="anonymous")
    action: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    target_type: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    target_id: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    detail: Mapped[str] = mapped_column(Text, nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,
                                                 default=_utcnow)


TABLES = [
    User, Profile, VisaType, Application,
    Permit, EntryExitRecord, Announcement, AuditLog,
    AdminSession, VisaFreeCountry, ConfigEntry, Faq,
]

# 日期设置键（admin-config 的 save_date）
DATE_CONFIG_KEYS = ("date.effective", "date.announcement")

# 用户 token 黑名单键前缀（登出时写入 config 表）
BLACKLIST_PREFIX = "blacklist:"
