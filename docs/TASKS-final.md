# TASKS

> **归档历史快照（非当前任务板）**：本文记录2026-10阶段的计划与完成状态；其中“部署联调进行中”和 Cloud Studio 公网验证为历史记录，当前服务状态、可用性及数据均未核验。本次审查未部署；现行状态以根目录 `README.md` 与 `docs/SECURITY.md` 为准。

> 版本：**Tianora FG FRIA 1 Aether**
> 技术蓝图与历史记录见 `docs/ENGINEERING-LOG-final.md`。

## 历史阶段（截至 2026-10-07）

**当时记录：Phase B 已完成 / Phase C（部署联调）标记为进行中；这不是当前部署状态。**

后端 **31** 个接口（业务 4 + 账户 4 + 官员 23）+ SQLite **12** 张表已实现；前端 **22** 页，其中 15 页已接入后端（挂载 `api.js` 的页面合计 16 页），四语 **477** key。
剩余：`TCW-004` Supabase 迁移、`TCW-005` PDF 真生成、`TOW-LINK-003` 待裁定。

> 本清单**不按编号顺序**校核：编号大小不代表完成先后，做完即在对应行画 `[x]` 并到 `docs/ENGINEERING-LOG-final.md` §4 补一行变更记录。

## 已完成

- [x] T-001 初始化仓库
- [x] T-002 主页面
- [x] TOW-003 四语机制
- [x] TOW-004 注册指南页
- [x] TOW-005 三子模块入口
- [x] TOW-006 入境卡表单
- [x] TOW-007 身份更新表单
- [x] TOW-008 三栏申请页
- [x] TOW-009 身份查询页
- [x] TOW-010 入籍占位页
- [x] TOW-010-UPPER 前端收尾
- [x] TOW-010-UPPER-B 文档升级
- [x] TOW-010-FIT-FINAL 缺陷修补
- [x] TOW-010-DOC-RESET 文档瘦身
- [x] TOW-UPPER-ULTRA 去玩具化视觉重构
- [x] TOW-UPPER-ULTRA-FIX 清除 AI 生成国家象征物
- [x] TOW-FINAL Phase A 封版（离线预览单文件 + 三项文档封版）
- [x] TOW-CHANGE-001 内容替换与结构改动
- [x] TOW-CHANGE-002 用户账户 UI（注册 / 登录 / 我的 3 页）+ 地区下拉修正（7 项）+ 七项裁定同步
- [x] TOW-ADMIN-001 官员 / 管理员后台 UI 骨架（8 页 + 共用侧边栏 + 本地模拟登录 + 首页伪装入口）
- [x] TOW-ADMIN-002 后台写操作 TODO 注释补齐（20 处）+ 新建 docs/MANIFEST-final.md + 两个 zip 重打
- [x] TCW-003 后端补 27 个接口（账户 4 + 官员 23），库表 8 → 12，交付 backend-full-v2.zip
- [x] TOW-LINK-002 前端 11 页接入（账户 3 + 官员 8）+ 新增 `frontend/js/api.js`，交付 frontend-deploy-v2.zip

Phase A 封版：2026-10-05，前端 11 页定稿，下一阶段 TCW-001 待启动
Phase A 增补：2026-10-06，TOW-CHANGE-002 后前端 14 页，四语 337 key
Phase A 增补：2026-10-06，TOW-ADMIN-001 后前端 22 页，四语 468 key
Phase A 收尾：2026-10-07，TOW-ADMIN-002 后 TODO TCW-ADMIN 共 34 处，新增 docs/MANIFEST-final.md
Phase B 启动：2026-10-07，TCW-001 + TCW-002 完成（backend/ 骨架 + SQLite 8 表 + 4 接口），交付 backend-full.zip
TOW-LINK-001 完成：前端 4 处业务接入后端 + js/config.js，四语 470 key，双协议冒烟 22 页通过
历史云端验证记录（2026-10-07）：旧日志声称后端曾在腾讯云 Cloud Studio 测试 4 个接口；当前平台状态、服务可用性与数据均未核验，不能据此认定本次发布已部署。
TCW-003 + TOW-LINK-002 完成：2026-10-07，后端 31 个接口（业务 4 + 账户 4 + 官员 23）、库表 12 张、功能测试 55/55；前端账户 3 页 + 官员 8 页接入，双场景端到端 29/29，四语 477 key

## 进行中

（无）

## 待办（Phase B 起）

- [x] TCW-001 后端 FastAPI 骨架
- [x] TCW-002 数据库建表（SQLite，8 张表）
- [x] TCW-003 补 27 个接口：账户 4（register / login / me / logout）+ 官员 23（会话 3 / 列表详情 2 / 审核 3 / 签发 2 / 配置 7 / 管理 6），库表 8 → 12，JWT + PBKDF2 + 双角色鉴权 + 全量审计
- [ ] TCW-004 Supabase 迁移：SQLite → PostgreSQL（连接串不入库，走环境变量）
- [ ] TCW-005 签证签发 PDF 真生成：替换 `POST /api/v1/admin/issue/{tracking_number}/pdf` 的 501 占位

## 联调（TCW 之后 · TOW-LINK）

- [x] TOW-LINK-001 前端联调：4 处业务 `// TODO TCW-001` 改 fetch + 新增 `frontend/js/config.js`（后端地址）+ 请求体按 `docs/API-final.md` §3.1~§3.3 契约 + 失败回落 localStorage
- [x] TOW-LINK-002 前端联调：账户 3 页（register-account / login / my）+ 官员 8 页（`docs/ADMIN-SKELETON-final.md` §6 的 34 处 TODO）改 fetch，新增 `frontend/js/api.js`，四语 470 → 477 key
- [ ] TOW-LINK-003 `my.html` 的「我的申请列表」接入（后端需先补按用户查询端点，待裁定）

## 未排期（阶段二后）

- ~~官员后台~~（前端 UI 骨架已完成，见 TOW-ADMIN-001；未排期部分为后端接口 + 两级权限）
- ~~管理员后台~~（前端 UI 骨架已完成，见 TOW-ADMIN-001；未排期部分为后端接口）
- ~~用户注册登录~~（前端 UI 已完成，见 TOW-CHANGE-002；未排期部分为后端接口 + 密码哈希）
- 公告发布后台
- 面签预约流程
- 照片上传
- 特殊地区跳转
- 入籍申请正式开放

## 编号规则

**任务编号**（不分顺序看编号大小，做完即在本文件对应行画 `[x]`）：

| 前缀 | 含义 | 阶段 | 实例 |
|---|---|---|---|
| `T-00X` | 历史（前两项，不再改动） | Phase A | `T-001`、`T-002` |
| `TOW-00X` | Tianora / **O**nline / WorkBuddy | Phase A | `TOW-003` ~ `TOW-010` |
| `TOW-010-*` | 收尾变体（挂在 `TOW-010` 之后，不另开号段） | Phase A.5 | `TOW-010-UPPER`、`-UPPER-B`、`-FIT-FINAL`、`-DOC-RESET` |
| `TOW-UPPER-*` | 视觉重构 | Phase A.6 | `TOW-UPPER-ULTRA`、`TOW-UPPER-ULTRA-FIX` |
| `TOW-FINAL` / `TOW-HANDOFF` | 封版 / 交接（一次性，不带序号） | Phase A.7 | — |
| `TOW-CHANGE-00X` | 内容与 UI 变更 | Phase A → B | `TOW-CHANGE-001`、`-002` |
| `TOW-ADMIN-00X` | 官员后台 UI | Phase A → B | `TOW-ADMIN-001`、`-002` |
| `TOW-LINK-00X` | 前后端联调（后端先行，前端跟进） | Phase B / C | `TOW-LINK-001`、`-002`、`-003` |
| `TCW-00X` | Tianora / **C**omputer / WorkBuddy（从 `TCW-001` 重新计数） | Phase B / C | `TCW-001` ~ `TCW-005` |

**代码 TODO 标记**：`// TODO TCW-001: <端点>`（前台业务 / 账户）、`// TODO TCW-ADMIN: <端点>`（官员后台）。接入后端即删除，不接入的在行尾注「待裁定」。

**业务编号**（服务端下发，见 `docs/DATABASE-final.md` 编号体系）：

| 前缀 | 用途 |
|---|---|
| `TIA-{年}-{6位}` | 受理编号 |
| `TIA-ENTRY-{年}-{6位}` | 入境卡编号 |
| `TIA-UPDATE-{年}-{6位}` | 身份更新编号 |
| `TASV-{类型码}-{国籍}-{护照后4}-{2位随机}` | 签证编号 |
| `TAP-{年}-{6位}` | 许可编号（TCW-003 新增） |

**决策编号**：`D-0NN`，在三出新决策时于 `docs/ENGINEERING-LOG-final.md` §3 决策时间线顺序追加（当前 `D-001` ~ `D-053`）。

**接口计数口径**：一个「路径 + 方法」组合计为 1 个接口；同一路径的不同查询参数取值（`?status=pending` / `?status=reviewed`）**不重复计数**。当前全站 **31** = 业务 4 + 账户 4 + 官员 23。
