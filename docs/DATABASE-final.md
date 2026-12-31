# 数据库设计

> **VIRTUAL / FICTIONAL** — 虚构世界技术演示数据库，不存储任何真实身份信息。

状态：**已实现（TCW-001 + TCW-002 + TCW-003）**
表数：**12**（TCW-001/002 建 8 张；TCW-003 新增 4 张：`admin_sessions` / `visa_free_countries` / `config` / `faqs`）
引擎：**SQLite** · 文件：`backend/data/tianora.db`（`data/` 目录自动创建）
实现：`backend/app/models/tables.py`（SQLAlchemy 2.x ORM）· 建表入口 `backend/app/database.py::init_db()`（启动即建，幂等）

通用约定：

| 项 | 约定 |
|---|---|
| 主键 | 自增整数 `id` |
| 时间 | `created_at` 为 DATETIME（UTC）；业务时间字段（`submitted_at` / `issued_at` / `published_at`）保留前端传来的 ISO 8601 字符串 |
| 编号 | `tracking_number` / `application_number` / `permit_number` 均建唯一索引，大小写按大写比对 |
| 未列字段 | 契约外的表单字段原样进 `payload_json`（JSON 文本） |

---

## 1. users（用户）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `email` | VARCHAR(255) | 邮箱 | UNIQUE / INDEX |
| `password_hash` | VARCHAR(255) | 密码哈希（用户接口未实现，暂留空串） | |
| `full_name` | VARCHAR(255) | 姓名 | |
| `created_at` | DATETIME | 创建时间 | |

## 2. profiles（外国人虚拟档案）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `user_id` | INTEGER | 关联 `users.id`，可空 | FK → users.id |
| `full_name` | VARCHAR(255) | 姓名 | |
| `nationality` | VARCHAR(128) | 国籍 | |
| `passport_no` | VARCHAR(64) | 护照号 | UNIQUE / INDEX |
| `date_of_birth` | VARCHAR(32) | 出生日期 | |
| `email` | VARCHAR(255) | 邮箱 | |
| `phone` | VARCHAR(64) | 电话 | |
| `address_in_country` | TEXT | 境内住址 | |
| `region` | VARCHAR(64) | 地区短码（见 `docs/API-final.md` §4） | |
| `created_at` | DATETIME | 创建时间 | |

## 3. visa_types（签证 / 居留类型）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `code` | VARCHAR(8) | 类型码 `V` / `B` / `F` / `W` / `S` / `R` | UNIQUE / INDEX |
| `name_en` | VARCHAR(128) | 英文名 | |
| `name_zh_cn` | VARCHAR(128) | 简体中文名 | |
| `name_zh_tw` | VARCHAR(128) | 繁體中文名 | |
| `name_ja` | VARCHAR(128) | 日本語名 | |
| `is_active` | BOOLEAN | 是否启用 | |
| `created_at` | DATETIME | 创建时间 | |

> 首次启动自动写入 6 条种子（`docs/API-final.md` §1 类型码裁定）。

## 4. applications（申请）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `application_number` | VARCHAR(64) | 受理编号 `TIA-{年}-{6位}` / `TIA-UPDATE-{年}-{6位}` | UNIQUE / INDEX |
| `type` | VARCHAR(32) | `update` / `application` | INDEX |
| `holder_name` | VARCHAR(255) | 申请人姓名 | |
| `holder_passport_no` | VARCHAR(64) | 护照号 | |
| `status` | VARCHAR(32) | `pending` / `reviewing` / `approved` / `rejected` / `interview`，默认 `pending` | INDEX |
| `submitted_at` | VARCHAR(64) | 提交时间（ISO 8601 原文） | |
| `apply_type` | VARCHAR(32) | `tourist` / `other` / `pr`（`type=application`） | |
| `visa_subtype` | VARCHAR(32) | `work` / `study` / `business` / `family`（仅 `other`） | |
| `update_type` | VARCHAR(32) | `annual` / `prearrival`（`type=update`） | |
| `region` | VARCHAR(64) | 地区短码 | |
| `reason` | TEXT | 申请理由 | |
| `visa_number` | VARCHAR(64) | 现有签证编号（`type=update`） | |
| `nationality` | VARCHAR(128) | 国籍 | |
| `date_of_birth` | VARCHAR(32) | 出生日期 | |
| `email` | VARCHAR(255) | 邮箱 | |
| `phone` | VARCHAR(64) | 电话 | |
| `address_in_country` | TEXT | 境内住址（`data.address` → 落库名） | |
| `payload_json` | TEXT | 按类型分支字段原样留存（`tTripStart` / `pYears` / `ow*` / `os*` / `ob*` / `of*` 等） | |
| `created_at` | DATETIME | 创建时间 | |

## 5. permits（居留许可）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `permit_number` | VARCHAR(64) | 许可编号（mock 形如 `PR-2026-000845`） | UNIQUE / INDEX |
| `holder_name` | VARCHAR(255) | 持有人姓名 | |
| `holder_passport_no` | VARCHAR(64) | 护照号 | |
| `permit_type` | VARCHAR(32) | 许可类型，默认 `residence` | |
| `issued_at` | VARCHAR(32) | 签发日期 | |
| `valid_until` | VARCHAR(32) | 有效期至 | |
| `status` | VARCHAR(32) | 状态短码，默认 `pending` | |
| `created_at` | DATETIME | 创建时间 | |

## 6. entry_exit_records（出入境记录）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `tracking_number` | VARCHAR(64) | 受理编号 `TIA-ENTRY-{年}-{6位}` | UNIQUE / INDEX |
| `holder_name` | VARCHAR(255) | 持有人姓名 | |
| `passport_no` | VARCHAR(64) | 护照号（`data.fPassport` → 落库名） | |
| `nationality` | VARCHAR(128) | 国籍 | |
| `date_of_birth` | VARCHAR(32) | 出生日期 | |
| `arrival_airport` | VARCHAR(128) | 入境口岸 | |
| `departure_airport` | VARCHAR(128) | 出境口岸 | |
| `flight_no` | VARCHAR(64) | 航班号 | |
| `phone` | VARCHAR(64) | 电话 | |
| `email` | VARCHAR(255) | 邮箱 | |
| `travel_region` | VARCHAR(64) | 旅游地区短码 | |
| `address_in_country` | TEXT | 境内住址 | |
| `submitted_at` | VARCHAR(64) | 提交时间（ISO 8601 原文） | |
| `payload_json` | TEXT | 原始 `data` 全量留存 | |
| `created_at` | DATETIME | 创建时间 | |

## 7. announcements（公告）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `title` | VARCHAR(255) | 标题 | |
| `body` | TEXT | 正文 | |
| `level` | VARCHAR(32) | `info` / `warning` / `urgent`，默认 `info` | |
| `published_at` | VARCHAR(64) | 发布时间 | |
| `is_active` | BOOLEAN | 是否展示 | |
| `created_at` | DATETIME | 创建时间 | |

## 8. audit_logs（审计日志）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `actor` | VARCHAR(64) | 操作者，默认 `anonymous` | |
| `action` | VARCHAR(64) | 动作（`entry_exit.create` / `application.create` / `record.read`） | INDEX |
| `target_type` | VARCHAR(64) | 目标类型 | |
| `target_id` | VARCHAR(64) | 目标编号 | |
| `detail` | TEXT | 明细 | |
| `created_at` | DATETIME | 创建时间 | |

---

## 编号唯一性

`backend/app/services/numbering.py`：查 `applications.application_number` + `entry_exit_records.tracking_number` + `permits.permit_number` 排重，重复重新生成，最多 `NUMBERING_MAX_RETRY`（默认 10）次。

## 待迁移（Supabase PostgreSQL，TCW-004 起）

- SQLite → Supabase PostgreSQL 的连接与迁移脚本
- `payload_json` 文本列 → PostgreSQL `JSONB`
- 时间列改 `TIMESTAMPTZ`

---

## 9. admin_sessions（官员会话 · TCW-003 新增）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `username` | VARCHAR(64) | 官员用户名 | INDEX |
| `role` | VARCHAR(32) | 角色，默认 `admin`（当前仅一级） | |
| `token_jti` | VARCHAR(64) | JWT 的 `jti` | UNIQUE / INDEX |
| `issued_at` | VARCHAR(64) | 签发时间（ISO 8601） | |
| `expires_at` | VARCHAR(64) | 过期时间（unix 秒字符串） | |
| `revoked` | BOOLEAN | 是否已登出作废，默认 `false` | |
| `created_at` | DATETIME | 创建时间 | |

## 10. visa_free_countries（免签国 · TCW-003 新增）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `code` | VARCHAR(16) | 国家 / 地区代码（大写，如 `JPN`） | UNIQUE / INDEX |
| `name_en` | VARCHAR(128) | 英文名 | |
| `name_zh_cn` | VARCHAR(128) | 简体中文名 | |
| `name_zh_tw` | VARCHAR(128) | 繁體中文名 | |
| `name_ja` | VARCHAR(128) | 日本語名 | |
| `created_at` | DATETIME | 创建时间 | |

## 11. config（系统配置键值对 · TCW-003 新增）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `key` | VARCHAR(128) | 配置键 | UNIQUE / INDEX |
| `value` | TEXT | 配置值 | |
| `updated_at` | DATETIME | 更新时间（自动） | |

`key` 取值：

| key | 用途 |
|---|---|
| `date.effective` | 页脚生效日期（`PATCH /admin/config/dates`） |
| `date.announcement` | 公告日期（`PATCH /admin/config/dates`） |
| `blacklist:{jti}` | 用户登出后的 token 黑名单，value 存该 token 的 `exp` |

## 12. faqs（常见问题 · TCW-003 新增）

| 列 | 类型 | 说明 | 唯一 / 索引 |
|---|---|---|---|
| `id` | INTEGER | 自增主键 | PK |
| `question` | VARCHAR(255) | 问题 | |
| `answer` | TEXT | 回答 | |
| `category` | VARCHAR(64) | 分类，默认 `general` | |
| `is_active` | BOOLEAN | 是否展示，默认 `true` | |
| `created_at` | DATETIME | 创建时间 | |

## TCW-003 字段增补

| 表 | 新增列 | 说明 |
|---|---|---|
| `users` | — | `full_name` 已存在；`password_hash` 改为真实 PBKDF2 哈希（此前留空串） |
| `applications` | `reviewed_at` | 审核时间（approve / reject / request-info / issue 时写入） |
| `applications` | `nationality` / `email` / `phone` | 后台详情面板回填所需 |
| `audit_logs` | — | `actor` 列复用：官员写操作记 `admin:<username>`，用户记 `user:<id>` |

## 编号体系（TCW-003 增补）

| 前缀 | 形态 | 用途 |
|---|---|---|
| `TIA` | `TIA-{年}-{6位}` | 申请受理编号 |
| `TIA-ENTRY` | `TIA-ENTRY-{年}-{6位}` | 入境记录编号 |
| `TIA-UPDATE` | `TIA-UPDATE-{年}-{6位}` | 身份更新编号 |
| `TAP` | `TAP-{年}-{6位}` | **许可编号（TCW-003 新增）**，官员签发时下发 |
