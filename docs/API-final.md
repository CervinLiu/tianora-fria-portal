# API 文档 · 前后端契约

> **VIRTUAL / FICTIONAL** — 本文描述的是虚构世界演示系统的接口，不对接任何真实政务系统。
> **归档草案：**本文保留了早期契约与历史决策，部分非安全字段和流程已过时。当前安全行为以代码和 `docs/SECURITY.md` 为准；不要照搬旧存储、认证、编号或部署示例。
> 当前 OpenAPI 由运行中的 FastAPI 应用生成（`/docs`）。本项目尚未部署。

---

## 1. 通用约定

| 项 | 约定 |
|---|---|
| 前缀 | `/api/v1` |
| 协议 | HTTPS（本地联调阶段 `http://127.0.0.1:<port>`） |
| 请求 / 响应 | `application/json; charset=utf-8` |
| 时间格式 | ISO 8601（`submitted_at` 由前端 `new Date().toISOString()` 生成） |
| 语言 | 由前端 `localStorage["tianora.lang"]` 决定；接口返回**状态码与短码**，文案在前端翻译 |
| 认证 | 账户与官员 API 使用 bearer token；业务记录查询另见当前限制与 `docs/SECURITY.md` |
| 失败响应草案 | `{ "error": { "code": "NOT_FOUND", "message": "..." } }` |

### 编号体系（当前实现）

| 类型 | 格式 | 说明 |
|---|---|---|
| 申请编号 | `TIA-{year}-{32位大写十六进制}` | 服务端生成；忽略客户端提供值 |
| 入境记录编号 | `TIA-ENTRY-{year}-{32位大写十六进制}` | 服务端生成；忽略客户端提供值 |
| 更新申请编号 | `TIA-UPDATE-{year}-{32位大写十六进制}` | 服务端生成；忽略客户端提供值 |
| TAP 居留许可号 | 演示占位格式 | 正式格式尚未确认；不得把旧演示值视为规范 |

`record.type` 取值：`entry` / `update` / `application`。
申请进度状态短码：`pending` / `reviewing` / `approved` / `rejected` / `interview`。

#### 签证编号类型码（TOW-CHANGE-002 裁定 3）

> 原「签证编号格式待定」占位已消解，格式为 `TASV-{类型码}-{国家}-{护照后四位}-{2位数字}`。
> 示例：`TASV-V-China-0193-42`。

| 类型码 | 英文 | zh-CN | zh-TW | ja |
|---|---|---|---|---|
| `V` | Tourist Visa | 旅游签证 | 旅遊簽證 | 観光ビザ |
| `B` | Business Visa | 商务签证 | 商務簽證 | 商用ビザ |
| `F` | Family Visit Visa | 探亲签证 | 探親簽證 | 家族訪問ビザ |
| `W` | Work Visa | 工作签证 | 工作簽證 | 就労ビザ |
| `S` | Student Visa | 留学签证 | 留學簽證 | 留学ビザ |
| `R` | Permanent Residence | 永久居留 | 永久居留 | 永住 |

当前 5 条 mock 记录：`TASV-V-China-0193-42`、`TASV-B-USA-0154-78`、`TASV-S-Japan-8721-15`、`TASV-W-Germany-1208-63`、`TASV-F-France-4470-29`。

---

## 2. 四处 TODO 位置（前端现存占位）

> **归档说明：**以下 TODO 清单是历史契约溯源。现行表单直接向配置的 API 发请求；失败不生成编号、不把个人字段保存在本地。

| # | 文件 | 代码位置 | 占位注释 | 目标接口 |
|---|---|---|---|---|
| 1 | `frontend/entry-card.html` | `btnSubmit` 事件 | `// TODO TCW-001: POST /api/v1/entry-exit` | `POST /api/v1/entry-exit` |
| 2 | `frontend/update.html` | `btnSubmit` 事件 | `// TODO TCW-001: POST /api/v1/applications (type=update)` | `POST /api/v1/applications` |
| 3 | `frontend/apply.html` | `btnSubmit` 事件 | `// TODO TCW-001: POST /api/v1/applications` | `POST /api/v1/applications` |
| 4 | `frontend/query.html` | `resolve()` 之后 | `// TODO TCW-001: GET /api/v1/records/{tracking_number}` | `GET /api/v1/records/{tracking_number}` |

> 第 2、3 项指向同一端点，靠 `type` 字段区分（见 §3.2 / §3.3）。

### 2.1 用户账户接口占位（TOW-CHANGE-002 新增，4 处）

> **归档说明：**账户页面现仅使用后端认证；失败时不使用本地账户或本地会话回退。

| # | 文件 | 代码位置 | 占位注释 | 目标接口 |
|---|---|---|---|---|
| A | `frontend/register-account.html` | `registerForm` submit | `// TODO TCW-001: POST /api/v1/auth/register` | `POST /api/v1/auth/register` |
| B | `frontend/login.html` | `loginForm` submit | `// TODO TCW-001: POST /api/v1/auth/login` | `POST /api/v1/auth/login` |
| C | `frontend/my.html` | IIFE 顶部会话读取 | `// TODO TCW-001: GET /api/v1/auth/me` | `GET /api/v1/auth/me` |
| D | `frontend/my.html` | `btnLogout` 事件 | `// TODO TCW-001: POST /api/v1/auth/logout` | `POST /api/v1/auth/logout` |

另有 `my.html` 的 `// TODO TCW-001: GET /api/v1/records`（记录列表，与第 4 项同源）。**TCW-003 未包含该端点，仍保留 TODO，待裁定**（见 §9.6）。

历史本地模拟账户存储已移除。API 客户端加载时会清理遗留的账户、会话与记录键。

---

## 3. 请求体契约（前端 payload → 后端 schema）

### 3.1 `POST /api/v1/entry-exit`（入境卡）

| 前端 payload 字段 | 建议后端 schema 字段 | 类型 | 说明 |
|---|---|---|---|
| `tracking_number` | — | string | 不信任客户端值；服务端生成编号 |
| `type` | `type` | enum | 固定 `entry` |
| `holder_name` | `holder_name` | string | 取自 `fName` |
| `submitted_at` | `submitted_at` | timestamptz | ISO 8601 |
| `data.fPassport` | `passport_no` | string | |
| `data.fName` | `full_name` | string | |
| `data.fNationality` | `nationality` | string | |
| `data.fDob` | `date_of_birth` | date | |
| `data.fArrival` | `arrival_airport` | string | |
| `data.fDeparture` | `departure_airport` | string | |
| `data.fFlight` | `flight_no` | string | |
| `data.fPhone` | `phone` | string | |
| `data.fEmail` | `email` | string | |
| `data.fTravelRegion` | `travel_region` | enum | 见 §4 |
| `data.fAddress` | `address_in_country` | string | |

> 入境卡的 `data` 键名直接沿用控件 id（`fXxx`）。TCW-002 建表时建议采用第三列命名，并在 TCW-001 的 schema 中做一次显式重命名，回填本文。

### 3.2 `POST /api/v1/applications`（身份更新，`type=update`）

| 前端 payload 字段 | 建议后端 schema 字段 | 类型 | 说明 |
|---|---|---|---|
| `tracking_number` | — | string | 不信任客户端值；服务端生成编号 |
| `type` | `type` | enum | 固定 `update` |
| `holder_name` | `holder_name` | string | 取自 `fName` |
| `submitted_at` | `submitted_at` | timestamptz | |
| `data.visa_number` | `visa_number` | string | 现有签证编号 |
| `data.passport_no` | `passport_no` | string | 只读，来自签证导入 |
| `data.nationality` | `nationality` | string | 只读，来自签证导入 |
| `data.update_type` | `update_type` | enum | `annual` / `prearrival`（TOW-CHANGE-001 起**删除 `infochange`**，见 CONTENT-REVIEW B-13-2） |
| `data.region` | `region` | enum | 见 §4 |
| ~~`data.change_detail`~~ | ~~`change_detail`~~ | text | **deprecated**：前端自 TOW-CHANGE-001 起不再提交该字段，后端无需建此列 |
| `data.reason` | `reason` | text | |
| `data.extra` | `extra` | text | 可空 |

### 3.3 `POST /api/v1/applications`（身份申请，`type=application`）

| 前端 payload 字段 | 建议后端 schema 字段 | 类型 | 说明 |
|---|---|---|---|
| `tracking_number` | — | string | 不信任客户端值；服务端生成编号 |
| `type` | `type` | enum | 固定 `application` |
| `holder_name` | `holder_name` | string | 取自 `aName` |
| `submitted_at` | `submitted_at` | timestamptz | |
| `data.apply_type` | `apply_type` | enum | `tourist` / `other` / `pr` |
| `data.visa_subtype` | `visa_subtype` | enum | `work` / `study` / `business` / `family`，仅 `other` |
| `data.passport_no` | `passport_no` | string | |
| `data.nationality` | `nationality` | string | |
| `data.date_of_birth` | `date_of_birth` | date | |
| `data.email` | `email` | string | |
| `data.phone` | `phone` | string | |
| `data.address` | `address_in_country` | string | |
| `data.region` | `region` | enum | 见 §4 |
| `data.tTripStart` / `data.tTripEnd` / `data.tAccommodation` / `data.tFunds` | `trip_start` / `trip_end` / `accommodation` / `funds` | — | 仅 `tourist` |
| `data.pYears` / `data.pTax` / `data.pCriminal` | `residence_years` / `tax_record` / `criminal_record` | — | 仅 `pr` |
| `data.owEmployer` / `data.owPosition` / `data.owPeriod` | `employer` / `position` / `period` | — | 仅 `work` |
| `data.osSchool` / `data.osMajor` / `data.osDuration` | `school` / `major` / `duration` | — | 仅 `study` |
| `data.obInviter` / `data.obPurpose` / `data.obStayDays` | `inviter` / `purpose` / `stay_days` | — | 仅 `business` |
| `data.ofHostName` / `data.ofRelationship` / `data.ofHostVisa` | `host_name` / `relationship` / `host_visa` | — | 仅 `family` |

### 3.4 `GET /api/v1/records/{tracking_number}`（最少状态查询）

| 项 | 当前行为 |
|---|---|
| 路径参数 | 仅接受 `TIA[-UPDATE|-ENTRY]-{year}-{32位十六进制}`；格式不符视为未找到 |
| 响应 | 只返回受理编号、类型、提交时间和状态；不返回姓名、护照、邮箱、电话、地址或个人表单字段 |
| 未找到 | `404`，不回显编号或个人信息 |
| 前端当前行为 | 只查询配置的后端；请求失败不回落到 localStorage 或 mock 记录 |

---

## 4. 地区枚举（`region` / `travel_region`）

联邦制设定，入境卡与申请**必填**地区字段。取值短码（前端 `value`，四语标签见 `region.*`）：

> TOW-CHANGE-001 更新：原 6 个常规地区短码全部废弃，替换为下列新行政单位。

> TOW-CHANGE-002 更新：下拉改为 **7 项**。`special` 已从下拉移除（i18n key `region.special` 保留备用），新增 `other` 作为唯一的常规可提交选项。

| 短码 | zh-CN | en | 性质 | 前端行为 |
|---|---|---|---|---|
| `""` | — 请选择 — | — Please select — | 占位 | 必填校验（vSelect） |
| `other` | 其他地区 | Other Region | **常规** | 正常进入下一步 / 正常提交 |
| `guangan` | 广安道 | Guang'an Circuit | 特殊 | 显示 `region.special_notice` + 占位按钮，**阻止下一步** |
| `free-island` | 自由岛特别行政区 | Free Island Special Administrative Region | 特殊 | 同上 |
| `singapore-sa` | 新加坡南亚特别行政区 | Singapore South Asia Special Administrative Region | 特殊 | 同上 |
| `socialist-union` | 联邦内社会主义联盟 | Socialist Union within the Federation | 特殊 | 同上 |
| `beian` | 北安王国 | Kingdom of Beian | 特殊 | 同上 |
| `nanan` | 南安共生共和国 | Nanan Symbiotic Republic | 特殊 | 同上 |

> 按 CONTENT-REVIEW B-13-6：全部 6 个新行政单位同时属「特殊地区」范围，跳转方式为占位，域名留空。占位按钮点击后显示 `common.msg.not_open`（未开放）。

特殊判定常量（三页各自内联，值一致）：

```js
var SPECIAL_REGIONS = [
  'guangan', 'free-island', 'singapore-sa',
  'socialist-union', 'beian', 'nanan'
];
```

涉及页面：`entry-card.html`（`fTravelRegion`）、`update.html`（`fRegion`）、`apply.html`（`aRegion`）。

后端应对 6 个特殊码单独处理或明确拒绝；具体流程尚未定义，属「阶段二后规划」。

---

## 5. 数据存储与编号（当前实现）

业务表单仅向后端提交，不在浏览器本地保存姓名、证件号、联系方式、表单数据或离线副本。请求失败时不发放受理编号。服务端忽略客户端提供的编号，并使用操作系统安全随机源生成 128-bit 随机后缀。

`localStorage` 仅保存非敏感界面语言偏好；旧版账户、会话和 `tianora.records` 缓存在 API 客户端加载时清除。当前查询仅请求服务端 API，不再读取本地或 mock 记录。

---

## 6. 规划中的其余端点（Phase B 之后再细化）

`/api/v1/auth`、`/api/v1/residents`、`/api/v1/visa-types`、`/api/v1/permits`、`/api/v1/announcements`、`/api/v1/admin`。


---

## 7. 后端实现状态（TCW-001 + TCW-002 + TCW-003）

状态：**已实现**。FastAPI 骨架 + SQLite 本地库，未接 Supabase（迁移属 TCW-004）。
TCW-003 新增 **27 个接口**（账户 4 + 官员 23），详见 **§8 / §9**；接口总数 **31**。

| 组 | 数量 | 状态 |
|---|---|---|
| 业务（TCW-001/002） | 4 | ✅ 已实现（下表 1~4） |
| 账户（TCW-003） | 4 | ✅ 已实现（§8.1 ~ §8.4） |
| 官员会话（TCW-003） | 3 | ✅ 已实现（§9.1） |
| 官员列表 / 详情（TCW-003） | 2 | ✅ 已实现（§9.2，同一端点的 `status` 参数不计为第二个接口） |
| 官员审核动作（TCW-003） | 3 | ✅ 已实现（§9.3） |
| 官员签发（TCW-003） | 2 | ✅ 已实现（PDF 501 占位，§9.4） |
| 官员配置（TCW-003） | 7 | ✅ 已实现（§9.5） |
| 官员管理（TCW-003） | 6 | ✅ 已实现（§9.6） |

| # | 接口 | 状态 | 落库 / 读取 |
|---|---|---|---|
| 1 | `GET /api/v1/health` | ✅ 已实现 | — |
| 2 | `POST /api/v1/entry-exit` | ✅ 已实现 | 写 `entry_exit_records` |
| 3 | `POST /api/v1/applications` | ✅ 已实现 | 写 `applications`（`type=update` / `type=application` 分支） |
| 4 | `GET /api/v1/records/{tracking_number}` | ✅ 已实现 | 读 `applications` + `entry_exit_records` + `permits` |

数据库：**SQLite**，文件 `backend/data/tianora.db`，**12 张表**已建（字段见 `docs/DATABASE-final.md`）。

字段名对齐规则（本轮裁定）：

| 层 | 采用命名 | 说明 |
|---|---|---|
| 请求体 | 本文 §3.1 / §3.2 / §3.3 的**「前端 payload 字段」列** | 逐字沿用（`data.fPassport`、`data.tTripStart`、`data.owEmployer` 等），后端不改名 |
| 落库列 | 本文**「建议后端 schema 字段」列** | `passport_no`、`address_in_country`、`travel_region`、`date_of_birth` 等 |
| 契约外字段 | Pydantic `extra="allow"` 透传 | 存入 `payload_json`，不丢弃 |
| 响应体 | `query.html` 消费的键名 | `visas[]`（`visa_number` / `visa_type` / `valid_until` / `status`）、`permits[]`（`permit_number` / `issued_at` / `status`）、`applications[]`（`application_number` / `type` / `status` / `submitted_at`） |

补充裁定：

- **编号服务端下发**：服务端始终生成受理编号并忽略客户端提供值，查库排重；编号随机后缀为 128 bit。
- **`visas[]` 无独立签证表**：12 张表中不含 `visas` 表，条目由 `applications.visa_number` 推导，`visa_type` 取 `TASV-{类型码}-…` 的类型码在 `visa_types` 表中查得的英文名，`valid_until` 暂为空串。独立签证表属 TCW-003 之后规划。
- **公开查询最少化**：公开记录响应不含 `holder_passport_no` 或其他个人字段；当前白名单见 `backend/app/models/schemas.py` 与 `backend/app/services/store.py`。
- **未实现**：`GET /api/v1/records`（按用户列申请，`my.html` 待裁定）、PDF 真生成（§9.4 固定 501，TCW-005）、导出 CSV（`GET /admin/export/{table}.csv` 待裁定）、流程配置（`processes` 表待裁定）、官员两级权限、Supabase 迁移、特殊地区业务流程。

> **接口计数口径**：官员「列表 / 详情」按 2 个端点计（`GET /admin/applications` + `GET /admin/applications/{tracking_number}`）。
> `GET /admin/applications` 的 `?status=pending` / `?status=reviewed` 是同一端点的两种查询参数取值，**不重复计数**。
> 因此官员实际 **23** 个端点，全站 **31** 个 = 业务 4 + 账户 4 + 官员 23；磁盘依据为 `backend/app/api/routes*.py` 的 HTTP 装饰器计数。
- **鉴权**：账户与官员 token 均为 HS256 JWT，`Authorization: Bearer <token>`；详见 §8.0 / §9.0。

---

## 8. 账户接口（TCW-003 · 4 个）

### 8.0 通用约定

| 项 | 说明 |
|---|---|
| 前缀 | `/api/v1/auth` |
| 鉴权 | `Authorization: Bearer <token>`（`GET /auth/me`、`POST /auth/logout` 必带） |
| token | HS256 JWT，payload 含 `sub`（user_id）/ `role: "user"` / `jti` / `iat` / `exp`；密钥 `.env` 的 `AUTH_SECRET`，有效期 `AUTH_TOKEN_TTL_MINUTES`（默认 720 分钟） |
| 口令 | PBKDF2-HMAC-SHA256，16 字节随机盐，120000 轮，存 `users.password_hash` |
| 错误体 | `{"error": {"code": ..., "message": ...}}`；FastAPI 校验错误包在 `detail` 下 |
| 前端 | `register-account.html` / `login.html` / `my.html` 已接入（TOW-LINK-002） |

### 8.1 `POST /api/v1/auth/register`

| 项 | 内容 |
|---|---|
| 请求 | `{ "email": string, "password": string, "full_name"?: string }` |
| 响应 200 | `{ "user_id": int, "email": string, "status": "ok" }` |
| 响应 409 | `{"error":{"code":"CONFLICT","message":"Email already registered"}}` |
| 响应 422 | `{"error":{"code":"INVALID_INPUT","message":"email and password are required"}}` |
| 落库 | `users`（`password_hash` 存储，不回显）；`audit_logs` 记 `auth.register` |

### 8.2 `POST /api/v1/auth/login`

| 项 | 内容 |
|---|---|
| 请求 | `{ "email": string, "password": string }` |
| 响应 200 | `{ "token": string, "user_id": int, "email": string, "status": "ok" }` |
| 响应 401 | `{"error":{"code":"UNAUTHORIZED","message":"Invalid email or password"}}` |
| 前端 | 成功写入 `sessionStorage` 并跳 `my.html`；失败不使用本地认证回退 |

### 8.3 `GET /api/v1/auth/me`

| 项 | 内容 |
|---|---|
| 请求头 | `Authorization: Bearer <token>` |
| 响应 200 | `{ "user_id": int, "email": string, "full_name": string, "created_at": string(ISO) }` |
| 响应 401 | token 无效 / 过期 / 已登出（黑名单） |
| 前端 | `my.html` 加载即调用；失败清 token 并跳 `login.html` |

### 8.4 `POST /api/v1/auth/logout`

| 项 | 内容 |
|---|---|
| 请求头 | `Authorization: Bearer <token>` |
| 响应 200 | `{ "status": "ok" }` |
| 服务端 | 把 token 的 `jti` 写入 `config` 表 `blacklist:{jti}`，此后该 token 一律 401 |
| 前端 | 无论成败都清本地 token 并跳 `login.html` |

---

## 9. 官员接口（TCW-003 · 23 个）

### 9.0 通用约定

| 项 | 说明 |
|---|---|
| 前缀 | `/api/v1/admin` |
| 鉴权 | **全部 23 个端点中除 `POST /admin/login` 外**均需 `Authorization: Bearer <admin token>` |
| 角色 | token `role: "admin"`；用户 token（`role: "user"`）访问一律 **401**（角色隔离已实测） |
| 会话 | 登录写 `admin_sessions`（`token_jti` / `issued_at` / `expires_at` / `revoked`）；登出置 `revoked = True` |
| 权限级别 | 本轮只有一级，全部放行；两级权限（普通官员 / 主管）留后续 |
| 审计 | 官员写操作全量落 `audit_logs`，actor 形如 `admin:<username>` |
| 管理员凭据 | 必须通过 `.env` / 环境变量显式配置；无默认用户名或默认密码 |
| 前端 | 8 个 `admin-*.html` 已接入；token 存于 `sessionStorage`，无本地认证回退 |

### 9.1 会话 3 个

| # | 端点 | 请求 | 响应 |
|---|---|---|---|
| 1 | `POST /admin/login` | `{username, password}` | 200 `{token, username, role:"admin", status:"ok"}`；401 `UNAUTHORIZED` |
| 2 | `GET /admin/me` | — | 200 `{username, role, login_at}`；401 |
| 3 | `POST /admin/logout` | — | 200 `{status:"ok"}`；401 |

### 9.2 列表 / 详情 2 个

> **计数口径**：`GET /admin/applications` 是**同一个端点**，`status` 只是查询参数取值不同，因此只计为 1 个接口。
> 早期草稿按 `?status=pending` / `?status=reviewed` 拆成两行导致官员接口虚增为 24，本轮已修正为 **23**。

| # | 端点 | 说明 |
|---|---|---|
| 4 | `GET /admin/applications?status=…` | `status` 取 `pending`（默认）/ `reviewed` / `all` / 具体状态值；`reviewed` = `approved` + `rejected` + `info_requested` |
| 5 | `GET /admin/applications/{tracking_number}` | `{tracking_number}` 既接受受理编号（`TIA-…`），也接受数字 id；不存在 **404** |

响应：`{ "items": [AdminApplicationItem], "total": int }`；详情直接返回 `AdminApplicationItem`。

`AdminApplicationItem` 字段：`id`、`application_number`、`type`、`holder_name`、`holder_passport_no`、`nationality`、`email`、`phone`、`status`、`submitted_at`、`region`、`apply_type`、`visa_subtype`、`update_type`、`reason`、`reviewed_at`、`created_at`。

### 9.3 审核动作 3 个

| # | 端点 | 落库状态 |
|---|---|---|
| 6 | `POST /admin/applications/{id}/approve` | `approved` |
| 7 | `POST /admin/applications/{id}/reject` | `rejected` |
| 8 | `POST /admin/applications/{id}/request-info` | `info_requested` |

响应：`{ "id": int, "application_number": string, "status": string, "action": string }`；id 不存在 **404**。
三个动作同时写 `applications.reviewed_at`。

### 9.4 签发 2 个

| # | 端点 | 说明 |
|---|---|---|
| 9 | `POST /admin/issue/{tracking_number}` | 生成 `TAP-{年}-{6位}` 许可号写入 `permits`，申请状态转 `issued`；响应 `{permit_number, application_number, status:"issued", issued_at, valid_until}`；不存在 **404** |
| 10 | `GET /admin/issue/{tracking_number}/pdf` | **固定 501** `{"error":{"code":"NOT_IMPLEMENTED","message":"PDF generation is not implemented yet (TCW-005)"}}` |

### 9.5 配置 7 个

| # | 端点 | 请求 | 响应 |
|---|---|---|---|
| 11 | `GET /admin/config/visa-free` | — | `{items:[{code,name_en,name_zh_cn,name_zh_tw,name_ja,created_at}], total}` |
| 12 | `POST /admin/config/visa-free` | `{code, name_en?, name_zh_cn?, name_zh_tw?, name_ja?}` | 200 单条；已存在 **409**；`code` 空 **422** |
| 13 | `DELETE /admin/config/visa-free/{code}` | — | `{status:"ok"}`；不存在 **404** |
| 14 | `GET /admin/config/visa-types` | — | `{items:[{code,name_en,name_zh_cn,name_zh_tw,name_ja,is_active}], total}`（种子 6 条 V/B/F/W/S/R） |
| 15 | `POST /admin/config/visa-types` | `{code, name_en?, ...}` | 200 单条；已存在 **409**；`code` 空 **422** |
| 16 | `DELETE /admin/config/visa-types/{code}` | — | `{status:"ok"}`；不存在 **404** |
| 17 | `PATCH /admin/config/dates` | `{effective?: "YYYY-MM-DD", announcement?: "YYYY-MM-DD"}` | `{effective, announcement, updated_at}`；写入 `config` 表 `date.effective` / `date.announcement` |

### 9.6 管理 6 个

| # | 端点 | 请求 | 响应 |
|---|---|---|---|
| 18 | `GET /admin/announcements` | — | `{items:[{id,title,body,level,published_at,is_active}], total}` |
| 19 | `POST /admin/announcements` | `{title, body?, level?("info"), published_at?}` | 200 单条 |
| 20 | `GET /admin/faqs` | — | `{items:[{id,question,answer,category,is_active}], total}` |
| 21 | `POST /admin/faqs` | `{question, answer?, category?("general")}` | 200 单条 |
| 22 | `GET /admin/logs` | `?action=<动作>` `&date=YYYY-MM-DD ~ YYYY-MM-DD` | `{items:[{id,actor,action,target_type,target_id,detail,created_at}], total}`；最多 200 条倒序 |
| 23 | `POST /admin/danger/clear` | `{ "confirmation": "CLEAR_SYNTHETIC_DATA" }` | 默认关闭（`ALLOW_DANGEROUS_CLEAR=false` 时返回 404）；显式启用并确认后才清除演示数据 |

> **`my.html` 的「我的申请列表」**：提示词 B-1 要求 `GET` 该用户所有申请，但 TCW-003 的 27 个接口中没有「按用户列申请」端点，`/api/v1/records` 只有单号查询形态。**`my.html` 该处 TODO 保留，待裁定**。若后续实现，应新增受认证的服务端端点；不得通过浏览器本地存储枚举申请编号（旧方案已废弃）。
>
> **`admin-manage.html` 的流程（processes）与导出 CSV**：后端无对应表与端点，前端按钮仍为演示行为（toast），**待裁定**。
