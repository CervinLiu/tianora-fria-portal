# ADMIN SKELETON · 官员 / 管理员后台骨架

> **VIRTUAL / FICTIONAL** — 本项目为虚构世界技术演示，不代表任何真实政府或机构。
> 版本：**Tianora FG FRIA 1 Aether** · 建立任务：**TOW-ADMIN-001**（2026-10-06）
> 上游锚点：`docs/PROJECT_STATE-final.md`；页面骨架总表：`docs/UI-SKELETON-final.md`。

本文是 2026-10 的历史后台骨架记录，不是当前认证或运行说明。旧本地模拟登录已移除；当前以代码和 `docs/SECURITY.md` 为准。PDF 真生成和两级权限仍未完成。

---

## 1. 页面总表

| # | 页面 | 职责 | 状态 |
|---|---|---|---|
| 1 | `admin-login.html` | 官员登录：用户名 + 密码；由后端验证 | 已接后端 |
| 2 | `admin-dashboard.html` | 首页：欢迎语 + 4 张统计卡（全 0）+ 最近操作（空） | 骨架（无数据） |
| 3 | `admin-queue.html` | 待审申请：筛选栏（类型 / 日期 / 地区）+ 表头 + 空状态 | 骨架（无数据） |
| 4 | `admin-review.html` | 申请详情：申请人 / 申请信息占位 + 附件（暂无附件）+ 通过 / 驳回 / 补件 / 返回 | 骨架（无数据） |
| 5 | `admin-reviews.html` | 已审列表：筛选栏 + 表头 + 空状态 | 骨架（无数据） |
| 6 | `admin-issue.html` | 签证签发：编号检索 + 检索前占位 + PDF 占位区 + 签发按钮 + 编号格式说明 | 骨架（无签发） |
| 7 | `admin-config.html` | 系统配置 3 个 Tab：免签国（空 + 新增）/ 签证类型（静态 V/B/F/W/S/R）/ 日期设置（两个日期 + 保存） | 骨架（无数据） |
| 8 | `admin-manage.html` | 管理员控制台 6 个 Tab：公告 / FAQ / 流程介绍 / 数据库总览（5 项 0 + 导出 CSV）/ 审计日志（表 + 筛选）/ 危险区（清空 + 二次确认） | 骨架（无数据） |

`admin-login.html` 不带侧边栏；其余 7 页共用同一套侧边栏与顶栏。

---

## 2. 侧边栏结构（7 项）

| 顺序 | 菜单项 | key | 目标 |
|---|---|---|---|
| 1 | 首页 | `adminmenu.home` | `admin-dashboard.html` |
| 2 | 待审申请 | `adminmenu.queue` | `admin-queue.html` |
| 3 | 已审列表 | `adminmenu.reviews` | `admin-reviews.html` |
| 4 | 签证签发 | `adminmenu.issue` | `admin-issue.html` |
| 5 | 系统配置 | `adminmenu.config` | `admin-config.html` |
| 6 | 管理员控制台 | `adminmenu.manage` | `admin-manage.html` |
| 7 | 退出登录 | `adminmenu.logout` | 清除会话 → `admin-login.html` |

- 桌面端：固定 220px 左栏 + 右侧主区（`.admin-layout` flex）。
- 移动端（≤900px）：`.admin-hamburger` 展开 / 收起 `.admin-sidebar-menu`。
- 当前页对应 `<li class="admin-sidebar-item active">`，**每页有且仅有一个 `.active`**。
- `admin-review.html` 由待审列表行点击进入，高亮落在「待审申请」；列表无数据行时该入口暂不可达（预期）。

---

## 3. 样式类（全部追加在 `css/style.css` 末尾，纯原生）

| 类 | 用途 |
|---|---|
| `.admin-layout` | 后台 flex 布局（侧边栏 + 主区） |
| `.admin-sidebar` / `-brand` / `-menu` / `-item` / `.active` / `-logout` | 侧边栏容器、品牌行、菜单、菜单项、当前页高亮、退出项 |
| `.admin-hamburger` | 移动端菜单开关 |
| `.admin-main` / `.admin-topbar` / `.admin-welcome` | 主区、顶栏（欢迎语 + 退出）、欢迎语 |
| `.admin-stat-grid` / `.admin-stat-card` / `-label` / `-value` | 统计卡网格与卡片 |
| `.admin-table` / `.admin-table-head` / `.admin-table-empty` | 表格、表头、空状态 |
| `.admin-filter-bar` | 筛选栏 |
| `.admin-tabs` / `.admin-tab` / `.admin-tab-panel` | Tab 切换（`.admin-tab.active` 高亮） |
| `.admin-actions` / `.admin-action-btn` / `-approve` / `-reject` / `-info` | 操作按钮组与语义色（绿 / 红 / 描边金） |
| `.admin-danger-btn` | 危险操作按钮 |
| `.admin-note-panel` | 驳回 / 补件展开的备注输入区 |
| `.admin-pdf-area` / `.admin-pdf-note` | PDF 占位区与说明 |
| `.footer-link-decoy` | 首页伪装入口（次要文字色、无下划线、悬停不变金） |

---

## 4. 四语文案家族

| 家族 | 涵盖 |
|---|---|
| `adminlogin.*` | 登录页：标题 / 说明 / 用户名 / 密码 / 登录 / 忘记密码 / 未开放 / 错误 / 成功 |
| `adminmenu.*` | 侧边栏：品牌 + 7 项 + 移动端菜单按钮 |
| `admindash.*` | 首页：标题 / 欢迎语 / 4 个统计标签 / 最近操作 / 退出 |
| `adminqueue.*` | 待审：标题 / 空状态 / 筛选 / 表头 / 筛选选项 |
| `adminreview.*` | 详情：分区标题 / 字段 / 附件空态 / 三个动作 / 备注 / 返回 |
| `adminreviews.*` | 已审列表：标题 / 表头 / 空状态 |
| `adminissue.*` | 签发：编号 / 检索 / 检索前占位 / PDF 占位 / 签发 / 格式说明 |
| `adminconfig.*` | 配置：3 个 Tab / 免签国表头与空态 / 签证类型 / 日期 / 保存 / 未接入提示 |
| `adminmanage.*` | 控制台：6 个 Tab / 5 项统计 / 导出 / 日志表头 / 危险区与确认 |
| `admin.common.*` | 通用：演示提示 / 空数据 / 返回首页 / 筛选提交 |
| `visa.type.name.V/B/F/W/S/R` | 签证类型名称（配置页静态表复用） |
| `footer.link.decoy` | 首页伪装入口文案（文件错误，功能未开放 / File error, feature unavailable / 檔案錯誤，功能未開放 / ファイルエラー、機能未開放） |

---

## 5. 认证状态（历史 mock 已移除）

| 项 | 当前行为 |
|---|---|
| 管理员凭据 | 必须通过 `ADMIN_USERNAME` / `ADMIN_PASSWORD` 环境变量显式配置；无默认账号或默认密码 |
| 浏览器 token | `sessionStorage`；不回退到本地管理员会话 |
| 会话校验 | 由 `/api/v1/admin/me` 在服务端验证；失败时清 token 并返回登录页 |
| 权限范围 | 当前仅有一级管理员角色；不代表已完成生产权限治理 |

早期资料曾包含一个硬编码演示口令和 localStorage 会话。本仓库的历史描述已删除该口令；不要重建或复用它。

---

## 6. 目标接口占位（`// TODO TCW-ADMIN`）

> **TOW-LINK-002 已全部接入**：下表 3 类会话占位（合计 14 处）与 §6.1 的 20 处写操作已全部替换为真实 fetch，全仓 `// TODO TCW-ADMIN` **34 → 0**。接口文档见 `docs/API-final.md` §9。保留本表作为契约溯源。

| 页面 | 注释 | 目标接口 | 状态 |
|---|---|---|---|
| `admin-login.html` | `// TODO TCW-ADMIN: POST /api/v1/admin/login` | `POST /api/v1/admin/login` | ✅ 已接入 |
| 7 个后台页 | `// TODO TCW-ADMIN: GET /api/v1/admin/me` | `GET /api/v1/admin/me` | ✅ 已接入 |
| 7 个后台页 | `// TODO TCW-ADMIN: POST /api/v1/admin/logout` | `POST /api/v1/admin/logout` | ✅ 已接入 |

### 6.1 写操作 TODO 索引（TOW-ADMIN-002 补齐，共 20 处）

| # | 页面 | 动作 | 目标端点 | 状态 |
|---|---|---|---|---|
| 1 | `admin-login.html` | 登录校验通过 | `POST /api/v1/admin/login` | ✅ 已接入
| 2 | `admin-queue.html` | filter（筛选） | `GET /api/v1/admin/applications?status=pending` | ✅ 已接入
| 3 | `admin-queue.html` | 行查看（进详情） | `GET /api/v1/admin/applications/{tracking}` | ✅ 已接入
| 4 | `admin-review.html` | approve（通过） | `POST /api/v1/admin/applications/{id}/approve` | ✅ 已接入
| 5 | `admin-review.html` | reject（驳回） | `POST /api/v1/admin/applications/{id}/reject` | ✅ 已接入
| 6 | `admin-review.html` | request_info（补件） | `POST /api/v1/admin/applications/{id}/request-info` | ✅ 已接入
| 7 | `admin-reviews.html` | filter（筛选） | `GET /api/v1/admin/applications?status=reviewed` | ✅ 已接入
| 8 | `admin-issue.html` | 查询编号 | `GET /api/v1/admin/applications/{tracking_number}` | ✅ 已接入
| 9 | `admin-issue.html` | issue（签发） | `POST /api/v1/admin/issue/{tracking}` | ✅ 已接入
| 10 | `admin-config.html` | add_country（新增免签国） | `POST /api/v1/admin/config/visa-free` | ✅ 已接入
| 11 | `admin-config.html` | delete_country（删除免签国） | `DELETE /api/v1/admin/config/visa-free/{code}` | ✅ 已接入
| 12 | `admin-config.html` | add_type（新增签证类型） | `POST /api/v1/admin/config/visa-types` | ✅ 已接入
| 13 | `admin-config.html` | delete_type（删除签证类型） | `DELETE /api/v1/admin/config/visa-types/{code}` | ✅ 已接入
| 14 | `admin-config.html` | save_date（保存日期） | `PATCH /api/v1/admin/config/dates` | ✅ 已接入
| 15 | `admin-manage.html` | add_announcement（新增公告） | `POST /api/v1/admin/announcements` | ✅ 已接入
| 16 | `admin-manage.html` | add_faq（新增 FAQ） | `POST /api/v1/admin/faqs` | ✅ 已接入
| 17 | `admin-manage.html` | add_process（新增流程段） | `POST /api/v1/admin/processes` | ⚠️ 待裁定（后端无端点）
| 18 | `admin-manage.html` | export_csv（导出 CSV） | `GET /api/v1/admin/export/{table}.csv` | ⚠️ 待裁定（后端无端点）
| 19 | `admin-manage.html` | filter_logs（筛选日志） | `GET /api/v1/admin/logs` | ✅ 已接入
| 20 | `admin-manage.html` | clear（清空演示数据） | `POST /api/v1/admin/danger/clear` | ✅ 已接入

会话类占位另有 14 处（7 个非登录页 × `GET /api/v1/admin/me` + `POST /api/v1/admin/logout`），全仓 `// TODO TCW-ADMIN` 合计 **34 处** → **TOW-LINK-002 后为 0 处**。

> **#17 / #18 说明**：`processes` 表与 `GET /admin/export/{table}.csv` 均不在 TCW-003 的 27 个接口范围内，前端按钮保留演示行为（toast），待裁定后再接入。

> **统一 fetch 工具**：全部接入走 `frontend/js/api.js` 的 `window.APP_API`；官员 token 存 `sessionStorage`。服务端不可达或会话校验失败时不接受本地模拟会话。

`admin-dashboard.html` 无任何写操作按钮，故只有会话类 2 处。

---

## 7. 首页伪装入口

| 项 | 内容 |
|---|---|
| 位置 | `frontend/index.html` 页脚 Information 栏**最后一行** |
| 标签 | `<a href="admin-login.html" class="footer-link-decoy" data-i18n="footer.link.decoy">` |
| 文案 | 文件错误，功能未开放 / File error, feature unavailable / 檔案錯誤，功能未開放 / ファイルエラー、機能未開放 |
| 视觉 | 字号与其他页脚链接一致；颜色 `var(--text-secondary)`；悬停**不**变金；无下划线 |
| 行为 | 点击正常进入 `admin-login.html` |
| 范围 | **仅 index.html 有**；其余 13 个既有页面不暴露任何后台入口 |

设计意图：后台不作为公开导航项存在，外观上像一个「坏掉的链接」，只有知道的人才点得进去。

---

## 8. 本轮不做（明确红线）

> TOW-ADMIN-001 的红线在 **TOW-LINK-002 后部分解除**：列表 / 统计 / 日志已接后端真实数据，会话已改为后端 token；**PDF 真生成**与**两级权限**仍属后续（TCW-005 / TCW-012）。

| 项 | 说明 |
|---|---|
| 真实数据 | 所有列表 / 统计 / 日志一律为空或 0，不接任何接口 |
| PDF 真生成 | `admin-issue.html` 只有占位区，签发按钮仅提示未接入 |
| 两级权限 | 只有一级（登录即可见全部 7 页），**不做**普通官员 / 主管区分 |
| 后端会话 | 使用服务端 JWT 和会话校验；部署仍需单独做生产安全审查 |
| 真实文件 | 不生成、不签发任何证件；附件一律「暂无附件」 |
