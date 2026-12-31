# MANIFEST · 项目产出物清单

> **归档历史快照（非当前操作指南）**：本文保留旧阶段记录，其中流程、文件清单、部署状态和安全描述可能已过时。当前事实以仓库根目录 `README.md` 与 `docs/SECURITY.md` 为准。历史演示口令和个人联系信息已脱敏。

> **VIRTUAL / FICTIONAL** — 本项目为虚构世界技术演示，不代表任何真实政府或机构。
> 版本：**Tianora FG FRIA 1 Aether** · 建立任务：**TOW-ADMIN-002**（2026-10-07）
> 上游锚点：`docs/PROJECT_STATE-final.md` · 目录树真值源：`docs/FILE-TREE-final.txt`（与 HANDOFF §1 同源）

本文列出全部产出物及其用途与状态。图例：✅ 可用 · ⏳ 前端已做后端未接 · 🚫 占位 / 未实现。

---

## 1. frontend/（22 页）

| 文件 | 用途 | 状态 |
|---|---|---|
| index.html | 门户首页 | ✅ 可用 |
| register-guide.html | 注册指南 | ✅ 可用 |
| register.html | 注册三子模块入口 | ✅ 可用 |
| entry-card.html | 入境卡四步 | ✅ 可用 |
| update.html | 身份更新四步 | ✅ 可用 |
| apply.html | 身份申请三类型 | ✅ 可用 |
| query.html | 身份查询 | ✅ 可用 |
| naturalization.html | 入籍占位 | ✅ 可用 |
| faq.html | 常见问题 | ✅ 可用 |
| about.html | 关于 | ✅ 可用 |
| accessibility.html | 无障碍 | ✅ 可用 |
| register-account.html | 用户注册 | ⏳ 本地模拟 |
| login.html | 用户登录 | ⏳ 本地模拟 |
| my.html | 我的 | ⏳ 本地模拟 |
| admin-login.html | 官员登录 | ⏳ 本地模拟 |
| admin-dashboard.html | 后台首页 | ⏳ 无数据 |
| admin-queue.html | 待审列表 | ⏳ 无数据 |
| admin-review.html | 申请详情 | ⏳ 无数据 |
| admin-reviews.html | 已审列表 | ⏳ 无数据 |
| admin-issue.html | 签证签发 | ⏳ PDF 占位 |
| admin-config.html | 系统配置 | ⏳ 无数据 |
| admin-manage.html | 管理员控制台 | ⏳ 无数据 |

## 2. frontend/css/style.css

全站唯一样式文件（`2211` 行）。按任务分块、只允许尾部追加，现有分块：基础变量与版式 / 表单 / 页脚 / 账户导航 / **后台 admin 块（TOW-ADMIN-001）** / 响应式 ≤900px / 打印规则。
后台块内含 `.admin-layout`、`.admin-sidebar`、`.admin-stat-card`、`.admin-table`、`.admin-tab`、`.admin-action-btn`、`.admin-danger-btn`、`.admin-hamburger`、`.footer-link-decoy` 等。

## 3. frontend/js/

| 文件 | 用途 |
|---|---|
| i18n.js | 四语引擎 + 内联 FALLBACK + `replaceYear()`（`2016` 行） |
| config.js | API origin 由代码配置；不读取 URL 参数或 localStorage 覆盖 |
| api.js | **TOW-LINK-002 新增**：统一 fetch 工具，`window.APP_API`（`request` / `get` / `post` / `patch` / `del` / `userToken` / `setUserToken` / `adminToken` / `setAdminToken` / `isOffline` / `message`），自动带 `Authorization: Bearer`、5 秒超时、网络层失败统一 `status = 0` |
| storage.js | 已在安全审查中删除；浏览器不再保存本地记录 |

## 4. frontend/js/mock/

| 文件 | 用途 |
|---|---|
| visas.js | 虚构签证数据（TASV 格式），暴露 `window.MOCK_VISAS.find()` |
| records.js | 已在安全审查中删除；查询仅使用服务端 API |

## 5. frontend/locales/

四个 json：`en.json`（默认）/ `zh-CN.json` / `zh-TW.json` / `ja.json`，各 **477 key**（TOW-LINK-001 +2：`common.msg.offline_fallback` / `common.msg.offline_fallback_hint`；TOW-LINK-002 +7：`adminqueue.btn.view` / `adminconfig.btn.delete` / `adminconfig.prompt.code` / `adminconfig.prompt.type` / `adminconfig.msg.saved` / `adminmanage.prompt.announcement_title` / `adminmanage.prompt.faq_question` / `adminmanage.msg.cleared`），四语集合完全一致，并与 `i18n.js` 内联 FALLBACK 零差异。

## 6. backend/（TCW-001 + TCW-002 + TCW-003 已建）

| 文件 | 状态 |
|---|---|
| app/main.py | ✅ FastAPI 入口（CORS + 路由 + 建表 + 404） |
| app/config.py | ✅ pydantic-settings 配置（+ `AUTH_SECRET` / `AUTH_TOKEN_TTL_MINUTES` / `ADMIN_USERNAME` / `ADMIN_PASSWORD`）|
| app/database.py | ✅ SQLite 引擎 / 会话 / init_db() |
| app/api/routes.py | ✅ 业务 4 个接口 |
| app/api/routes_auth.py | ✅ **TCW-003 新增**：账户 4 个接口 |
| app/api/routes_admin.py | ✅ **TCW-003 新增**：官员 23 个接口 |
| app/api/deps.py | ✅ **TCW-003 新增**：`current_user` / `current_admin` 鉴权依赖 |
| app/services/security.py | ✅ **TCW-003 新增**：JWT HS256（纯标准库）+ PBKDF2 口令哈希 |
| app/models/schemas.py | ✅ Pydantic 模型 |
| app/models/tables.py | ✅ **12 张表**（TCW-003 新增 `admin_sessions` / `visa_free_countries` / `config` / `faqs`）|
| app/services/store.py | ✅ 落库与联合查询 |
| app/services/numbering.py | ✅ 编号生成与排重（TCW-003 增 `TAP`）|
| data/.gitkeep | ✅ 数据目录占位 |
| requirements.txt / .env.example / Dockerfile | ✅ |
| README.md | ✅ 启动与接口说明 |

FastAPI + SQLAlchemy + **SQLite**（`backend/data/tianora.db`），端口 7860。
接口总数 **31**（业务 4 + 账户 4 + 官员 23）。
Supabase 迁移（TCW-004）、PDF 真生成（TCW-005）未开始，见 §11 总览。

## 7. docs/

| 文件 | 用途 |
|---|---|
| ADMIN-SKELETON-final.md | 后台骨架真值源：8 页清单 / 侧边栏 / 样式类 / 四语家族 / 演示账号 / 待删除模拟逻辑 / TODO 接口索引 |
| API-final.md | 前后端契约：编号体系、TODO 列表、payload 字段映射、签证类型码、**§7 实现状态（32 接口）**、**§8 账户接口**、**§9 官员接口** |
| BACKEND-TEST-NOTES-final.md | TCW-001 + TCW-002 云端测试记录（2026-10-07）：环境 / 4 接口结果 / 字段名问题 / 转 TOW-LINK-001 |
| CHANGELOG-ULTRA-final.md | TOW-UPPER-ULTRA / -FIX 变更清单（编号 · 类型 · 文件 · 描述） |
| CONTENT-REVIEW-final.md | 已确认虚构内容清单（B-1 ~ B-15），TOW-CHANGE-001 / TOW-ADMIN-001 的消费源 |
| CONTENT-REVIEW-EXECUTED-final.md | TOW-CHANGE-001 执行记录：已做 / 推迟 / 矛盾待裁定 |
| DATABASE-final.md | 数据库设计（✅ 已填写：12 张表字段级结构） |
| CLOUD-STUDIO-LOG-final.md | 腾讯云 Cloud Studio 部署实录：环境 / 15 步时间线 / 关键路径 / 4 个坑 / 已通过项 / TOW-LINK-001 待办 |
| DEPLOY-final.md | 部署方案：GitHub Pages / Cloudflare Worker + HF Spaces(7860) + Supabase |
| DISCLAIMER-final.md | 中英双语免责声明（权威版本） |
| ENGINEERING-LOG-final.md | 工程日志：技术蓝图、决策时间线 D-001~D-055、变更日志、阶段规划 |
| FILE-TREE-final.txt | 纯文本目录树，与 HANDOFF §1 同源，供外部工具比对 |
| HANDOFF-final.md | 交接说明：目录树 / 相对路径绑定 / 后端接入点业务 4 + 账户 4 + **后台 20** / 运行步骤 / 约定速查 |
| MANIFEST-final.md | 本文：全部产出物清单与状态总览 |
| PRD-final.md | 产品需求文档 |
| PROJECT_STATE-final.md | **锚点文件**：项目标识 / 当前状态 / 关键约定 / 文件清单 / 遗留追踪 / 关键裁定 |
| TASKS-final.md | 任务清单：Phase A 21 项已完成，Phase B 待办自 TCW-001 起（含后台 TCW-007~012） |
| UI-SKELETON-final.md | 页面骨架与组件约定：22 页清单 / 共用结构 / i18n 机制 / 地区下拉 7 项 / 签证类型码 / TODO 契约 / 红线 |
| preview/index-preview.html | 首页离线预览单文件（见 §8） |

## 8. docs/preview/

| 文件 | 用途 |
|---|---|
| index-preview.html | 首页离线预览单文件（CSS / JS 已内联，`4716` 行；内链回指 `../frontend/`；仅视觉参考，非交付物） |

## 9. 根目录

| 文件 | 用途 |
|---|---|
| README-final.md | 项目说明 + 中英双语免责声明 |
| .gitignore | Python / Node / 环境变量 / IDE / 生成物忽略规则 |

## 10. 压缩包

> **全部 6 个包于 2026-10-07 21:31 统一重打**（同一时刻，内容取自同一份磁盘快照）。
> 新鲜度判据：① 磁盘应入包文件零遗漏；② 包内每条目与磁盘逐字节 md5 相同。由 `s53_pack_all.py` 自动校验。
> **历史打包记录（不可作为当前发布包）**：下表记录2026-10阶段的压缩包和建议目标；这些 ZIP 均早于本次安全修复，禁止直接部署或上传。当前只使用本次重新生成并经检查的源码包；当前发布状态见根目录 `README.md` 和 `docs/SECURITY.md`。

| 包 | 内容 | 规模 | 用途 |
|---|---|---|---|
| **backend-full-v2.zip** | `backend/` 全部内容，第一层 `app/` / `requirements.txt` / `Dockerfile`（不套 `backend/` 目录），含 31 个接口与 12 张表 | 21 条目 / 27,855 字节 | 历史后端包；已过期，不可直接部署 |
| **frontend-deploy-v2.zip** | `frontend/` 全部内容，第一层 `index.html`，含 `js/api.js` + `js/config.js` | 33 条目 / 182,977 字节 | 历史前端包；已过期，不可直接部署 |
| **Tianora-FRIA-Portal-1-Aether.zip** | 全项目（按 `FILE-TREE-final.txt` 打包，单一根目录 `Tianora-FRIA-Portal-1-Aether/`） | 89 条目（75 文件 + 14 目录）/ 378,145 字节 | **版本总括存档** |
| **docs-anchors-v2.zip** | 19 份 `docs/*-final.md` + 仓根 `README-final.md`（含校正后的接口计数与完整编号规则） | 19 条目 / 110,101 字节 | 锚点文档交付，与第三方协同或存档 |
| backend-full.zip | 同 `backend-full-v2.zip` 结构（早期同名包，内容已刷新） | 21 条目 / 27,855 字节 | 历史名保留，避免旧脚本引用失效 |
| frontend-deploy.zip | 同 `frontend-deploy-v2.zip` 结构（早期同名包，内容已刷新） | 33 条目 / 182,977 字节 | 历史名保留，避免旧脚本引用失效 |

## 11. 总览

| 项 | 数量 |
|---|---|
| 前端页面 | **22** |
| 云端部署 | 历史日志曾声称 2026-10-07 在腾讯云 Cloud Studio 通过 4 接口测试；当前部署状态未核验，本次未部署 |
| 四语 key | **477** |
| 后端接口实现 | **31 / 31**（业务 4 + 账户 4 + 官员 23）|
| 前端已接入接口 | **业务 4 + 账户 3 + 官员 8 = 15 页接入**；`index.html` 另挂载 `api.js` 备用，**挂载合计 16 页**（TOW-LINK-001 + TOW-LINK-002）|
| 数据库表实现 | **12 / 12**（TCW-002 + TCW-003：SQLite） |
| PDF 模板 | **0**（501 占位，待 TCW-005） |
| 后台接口 | **23 / 23 已实现**；写操作 20 处已接入 18 处（`processes` / 导出 CSV 待裁定） |
| `// TODO TCW-001` 占位 | **1** 处：`my.html` 的 `GET /api/v1/records`（待裁定）；业务 4 处 + 账户 4 处已接入 |
| `// TODO TCW-ADMIN` 占位 | **0**（会话 14 + 写操作 18 已接入；2 处待裁定） |

## 12. Backlog（登记裁定 2 ~ 5）

| # | 事项 | 去向 |
|---|---|---|
| 1 | 官员两级权限（普通官员 / 主管） | Phase D（见 TCW-012） |
| 2 | `admin-review.html` 无数据时暂不可达 | 属正常 —— 实际流程为「待审列表行点击进详情」，无数据行即无入口 |
| 3 | 演示账号 `admin` / `[removed historical demo credential]` 与本地模拟会话 | 后端接入后作为**离线兜底**保留（`ADMIN_USERNAME` / `ADMIN_PASSWORD` 由 `.env` 提供），前端仅在后端不可达时回落 |
| 4 | 后台打印样式 / 审计导出格式 | Phase B |
| 5 | 后台写操作的接口注释已补齐 | 本任务完成，共 20 处写操作 TODO（详见 ADMIN-SKELETON §6）；TOW-LINK-002 已接入 18 处 |
| 6 | `my.html`「我的申请列表」按用户查询端点 | **待裁定**：新增 `GET /api/v1/auth/records`，或复用单号查询 |
| 7 | `processes` 表与 `GET /admin/export/{table}.csv` | **待裁定**：后端补表与端点后接入 |
| 8 | 签发 PDF 真生成 | TCW-005（当前 `GET /admin/issue/{tracking}/pdf` 固定 501） |
