# UI-SKELETON · Tianora FG FRIA 1 Aether

> **归档历史快照（非当前操作指南）**：本文保留旧阶段记录，其中流程、文件清单、部署状态和安全描述可能已过时。当前事实以仓库根目录 `README.md` 与 `docs/SECURITY.md` 为准。历史演示口令和个人联系信息已脱敏。

> **VIRTUAL / FICTIONAL** — 本站为虚构世界观建设项目，仅用于技术演示，请勿上传任何真实证件。
> 本文件描述旧阶段前端页面骨架，**不是当前结构真值来源**。其中 `storage.js`、`MOCK_RECORDS` 和本地查询回退等设计均已废弃；当前页面与行为以实际源码、根目录 `README.md` 和 `docs/SECURITY.md` 为准。

- 版本：1.0 Aether
- 建立任务：TOW-CHANGE-002
- 本文件覆盖范围：前台页面总数 **14**（原 11 + 账户 3）
- 全站页面 **22 页** = 本文件 14 + 官员后台 8 页（结构见 `docs/ADMIN-SKELETON-final.md`）

> **范围划分**：本文件是「前台」骨架真值来源，官员后台 8 页另由 `docs/ADMIN-SKELETON-final.md` 描述。
> 下方「页面清单」表的行号 `#1 ~ #14` 只在本文件内编号，不代表全站序号。

---

## 1. 页面清单

| # | 文件 | 行数 | 用途 | 关键 DOM |
|---|---|---|---|---|
| 1 | `index.html` | 459 | 门户首页、公告、快捷查询 | `#quickTracking`、`.notice-slide`、`.notice-banner`、`.account-nav` |
| 2 | `register-guide.html` | 111 | 登记指南（占位） | `.content-page` |
| 3 | `register.html` | 130 | 身份注册与更新入口（三卡片） | `.entry-grid` |
| 4 | `entry-card.html` | 568 | 入境卡三步表单 | `#fTravelRegion`、`#regionSpecialBox`、`#btnSpecialRegion` |
| 5 | `update.html` | 516 | 身份更新四步表单 | `#fType`、`#fRegion`、`#regionSpecialBox` |
| 6 | `apply.html` | 625 | 身份申请（旅游/其它/永居） | `#aRegion`、`#regionSpecialBox`、`#oSubtype` |
| 7 | `query.html` | 490 | 身份查询 | `#trackingInput`、`.result-card` |
| 8 | `naturalization.html` | 118 | 归化入籍（占位） | `.content-page` |
| 9 | `faq.html` | 140 | 常见问题 | `.faq-list` |
| 10 | `about.html` | 127 | 关于本门户 | `.content-page` |
| 11 | `accessibility.html` | 127 | 无障碍声明 | `.content-page` |
| 12 | `register-account.html` | 256 | **用户注册** | `#registerForm`、`#rEmail`、`#rPassword`、`#rConfirm`、`#rAgree`、`#btnRegister` |
| 13 | `login.html` | 244 | **用户登录** | `#loginForm`、`#lEmail`、`#lPassword`、`#btnLogin`、`#btnForgot`、`#msgForgot` |
| 14 | `my.html` | 261 | **我的** | `#mEmail`、`#mRegisteredAt`、`#recordList`、`#recordEmpty`、`#btnLogout` |

静态资源（`frontend/js/`，均在磁盘实际存在）：

| 文件 | 行数 | 职责 | 建立任务 |
|---|---|---|---|
| `css/style.css` | 2211 | 全站样式（含 `TOW-ADMIN-001` 追加块） | T-002 起持续追加 |
| `js/i18n.js` | 2052 | 四语内核，含内联 `FALLBACK`（每语 477 key） | TOW-003 |
| `js/config.js` | 后端 API origin 代码配置；不接受 URL 参数或 localStorage 覆盖 | 当前实现 |
| `js/api.js` | 131 | 统一 fetch 工具 `window.APP_API`，自动带 `Authorization`、网络失败归 `status = 0` | TOW-LINK-002 |
| `js/mock/visas.js` | 70 | 虚构签证演示数据 | TOW-006 |
| `locales/{en,zh-CN,zh-TW,ja}.json` | — | 四语文案，**各 477 key** | TOW-003 |

> 改 `locales/*.json` 后必须重跑 FALLBACK 同步（每语 477 key、集合完全一致、与 `js/i18n.js` 零差异）。
> 挂载顺序：`js/i18n.js` → `js/storage.js` → `js/mock/*.js` → `js/config.js` → `js/api.js` → 页内业务脚本。

---

## 2. 共用骨架

每页结构固定，改动时不得增删层级：

```
<!DOCTYPE html> → head（4 个 link：Google Fonts ×3 + css/style.css）
  <div class="bg-decoration" aria-hidden="true">
  <header class="site-header">
      .lang-switch  → #langBtn / #langLabel / #langMenu（4 个 data-lang）
      [.account-nav] → 仅 index.html：登录 / 注册
      .title-block  → h1.title-script + .title-rule + .title-agency + .title-sub
  <main class="site-main">
      [.portal-banner] → 仅 index.html
      section.content-page 或 .step-panel 流程区
  <footer class="site-footer">
      .footer-info（3 列）→ .disclaimer + .footer-copyright ×2
  <div class="i18n-source" hidden>  → 动态文案源（见 §4）
  <script src="js/i18n.js"> [+ js/storage.js] [+ js/mock/*.js]
  <script> 内联业务脚本（IIFE，'use strict'）
```

### 2.1 大标题（红线）

`.title-script` 为 **Cinzel Decorative** 四语并列块，**永远不加 `data-i18n`**，
四语文本直接硬编码在 HTML 中，切语时不变化。

### 2.2 页脚三行（红线）

```html
<p class="disclaimer" data-i18n="footer.disclaimer">VIRTUAL / FICTIONAL — ...</p>
<p class="footer-copyright">© {year} Central Federal Government ...<br>天安联邦共和国中央联邦政府（虚拟）</p>
<p class="footer-copyright" data-i18n="footer.real_copyright">© {year} GCCE · TVUN · CVST Studio — All rights reserved</p>
```

`{year}` 由 `js/i18n.js` 的 `replaceYear()` 在每次 `applyMessages()` 后替换。

### 2.3 页脚 Information 列（9 项）

| 顺序 | 链接 | i18n key |
|---|---|---|
| 1 | `register-guide.html` | `footer.link.guide` |
| 2 | `register.html` | `footer.link.register_service` |
| 3 | `query.html` | `footer.link.query` |
| 4 | `faq.html` | `footer.link.faq` |
| 5 | `about.html` | `footer.link.about` |
| 6 | `accessibility.html` | `footer.link.a11y` |
| 7 | `login.html` | `footer.link.login` |
| 8 | `register-account.html` | `footer.link.register` |
| 9 | `my.html` | `footer.link.my` |

> `footer.link.register` 语义为「用户注册」（账户入口）；
> 指向 `register.html` 的「注册与更新」链接改用 `footer.link.register_service`。

---

## 3. 组件与样式类

| 类 / 结构 | 用途 | 出现页面 |
|---|---|---|
| `.content-page` / `.content-heading` / `.step-desc` | 内容页容器与标题 | 全部非首页 |
| `.form-stack` / `.form-group` / `.form-group-wide` / `.form-label` / `.form-input` | 表单 | 5 个表单页 |
| `.form-actions` / `.btn` / `.btn-primary` / `.btn-ghost` | 操作区与按钮 | 表单页、账户页 |
| `.alert` / `.alert-ok` / `.alert-error` | 提示条 | 全部交互页 |
| `.field-error` | 字段级错误（JS 动态创建） | 表单页 |
| `.review-list` / `.review-row` | 确认页键值列表 | entry-card / update / apply / my |
| `.region-special` / `.region-hint` | 特殊地区提示块 | entry-card / update / apply |
| `.record-list` / `.record-item` / `.record-link` / `.record-empty` | 我的申请记录 | my |
| `.content-subheading` | 二级小标题 | my |
| `.auth-switch` / `.form-check` | 账户页切换链接 / 同意勾选 | register-account / login |
| `.account-nav` / `.account-link` / `.account-sep` | 首页顶部账户入口 | index |
| `.notice-banner` / `.notice-tag-info` | 首页顶部独立公告 | index |
| `.i18n-source` | 隐藏翻译源容器 | 交互页 |
| `.back-home` | 返回首页链接 | 非首页 |

CSS 采用**尾部追加**纪律，每个改动块以 `/* ===== TOW-XXX: 说明 ===== */` 注释开头，
不改写既有规则（避免回归）。

---

## 4. i18n 机制

- 四语：`en`（默认）/ `zh-CN` / `zh-TW` / `ja`，由 `localStorage["tianora.lang"]` 持久化。
- 静态文案：元素加 `data-i18n="key"`，`title` 用 `data-i18n-title="key"`；
  `applyMessages()` 通过 `textContent` 写入（天然防 XSS）。
- 资源加载：`fetch('locales/{lang}.json')`；`file://` 下 fetch 失败时回落到
  `js/i18n.js` 内联的 `const FALLBACK`（由 `sync_i18n.py` 从 json 重新注入）。
- 动态文案：页面在 `.i18n-source` 隐藏容器中放置 `<span id data-i18n="key">`，
  JS 用 `txt(id)` 读取 `textContent`；切语后靠 `MutationObserver` 监听该容器触发重绘。
- 禁止引入第三方 i18n 库。

---

## 5. 本地模拟存储

```
localStorage["tianora.lang"]     = "en" | "zh-CN" | "zh-TW" | "ja"
localStorage["tianora.records"]  = [{ tracking_number, type, holder_name, submitted_at, data }]
localStorage["tianora.users"]    = [{ email, password, registered_at }]   ← TOW-CHANGE-002 新增
localStorage["tianora.session"]  = { email, login_at }                    ← TOW-CHANGE-002 新增
```

`js/storage.js` 暴露 `window.APP_STORAGE.{save, getAll, find}`，仅操作 `tianora.records`。

### 5.1 账户流程（TOW-LINK-002：后端优先，失败回落本地模拟）

| 页面 | 行为 |
|---|---|
| `register-account.html` | 校验邮箱格式 → 密码非空 → 两次一致 → 已勾选同意 → 查重；通过则写入 `tianora.users`，成功提示后 **1 秒跳 `login.html`**；已注册显示 `auth.register.msg.exists` |
| `login.html` | 校验邮箱 → 密码非空 → 与 `tianora.users` 比对；匹配写 `tianora.session` 并 1 秒跳 `my.html`；不匹配显示 `auth.login.msg.error`；「忘记密码」显示 `auth.login.msg.forgot_na`（未开放） |
| `my.html` | 无 `tianora.session` → `location.replace('login.html')`；否则显示邮箱 + 注册时间，列出 `tianora.records`（编号 / 类型 / 持有人 / 提交时间），点击跳 `query.html?tracking=编号`；空态显示 `auth.my.empty`；退出登录清 session 跳 `login.html` |

> **禁止出现「后端服务开发中」等字样**——全部按本地模拟完成，行为与入境卡提交一致。

> **TOW-LINK-002 接入后**：三页改为「后端优先，失败回落」。注册 / 登录走 `POST /api/v1/auth/*`，成功写 `localStorage["tianora.auth_token"]`；`my.html` 加载即 `GET /api/v1/auth/me`，失败（401 / 网络不可用）清 token 并跳 `login.html`；退出 `POST /api/v1/auth/logout` 后清本地。后端不可达时完全回落上表的本地模拟行为，不白屏。

---

## 6. 地区下拉（7 项）与特殊地区块

三个下拉 `entry-card.html#fTravelRegion`、`update.html#fRegion`、`apply.html#aRegion` 取值一致：

| # | value | i18n key | zh-CN | 性质 | 行为 |
|---|---|---|---|---|---|
| — | `""` | `region.select` | — 请选择 — | 占位（不计入项数） | 必填校验 `validation.select` |
| 1 | `other` | `region.other` | 其他地区 | **常规** | 正常下一步 / 正常提交 |
| 2 | `guangan` | `region.guangan` | 广安道 | 特殊 | 阻止 + 提示 |
| 3 | `free-island` | `region.free-island` | 自由岛特别行政区 | 特殊 | 阻止 + 提示 |
| 4 | `singapore-sa` | `region.singapore-sa` | 新加坡南亚特别行政区 | 特殊 | 阻止 + 提示 |
| 5 | `socialist-union` | `region.socialist-union` | 联邦内社会主义联盟 | 特殊 | 阻止 + 提示 |
| 6 | `beian` | `region.beian` | 北安王国 | 特殊 | 阻止 + 提示 |
| 7 | `nanan` | `region.nanan` | 南安共生共和国 | 特殊 | 阻止 + 提示 |

> 任务口径为「7 项」= `other` + 6 个特殊地区；DOM 中另有 1 个不可提交的占位 option（`""`），
> 故 `<select>` 内共 **8 个 `<option>`**。

特殊判定（三页各自内联，值一致）：

```js
var SPECIAL_REGIONS = [
  'guangan', 'free-island', 'singapore-sa',
  'socialist-union', 'beian', 'nanan'
];
```

特殊地区块（选中任一特殊码时显示，默认 `hidden`）：

```html
<div class="form-group form-group-wide region-special" id="regionSpecialBox" hidden>
  <p class="region-hint" id="regionSpecialHint" data-i18n="region.special_notice">…</p>
  <button class="btn btn-ghost" id="btnSpecialRegion" type="button" data-i18n="region.special_action">…</button>
  <p class="alert alert-error" id="msgSpecialRegion" data-i18n="common.msg.not_open" role="alert" hidden>…</p>
</div>
```

- 校验分支：`else if (SPECIAL_REGIONS.indexOf(region.value) !== -1)` → 显示块 + `showFieldError(id, 'regionSpecialHint')` + 设 `firstInvalid`。
- `change` 事件：`syncSpecialRegion()` 切换 `hidden`；`btnSpecialRegion` 点击显示 `msgSpecialRegion`（未开放）。
- `region.special` key 保留备用，**不出现在下拉中**。

---

## 7. 签证编号类型码

格式：`TASV-{类型码}-{国家}-{护照后四位}-{2位数字}`

| 类型码 | 英文 | zh-CN | zh-TW | ja |
|---|---|---|---|---|
| `V` | Tourist Visa | 旅游签证 | 旅遊簽證 | 観光ビザ |
| `B` | Business Visa | 商务签证 | 商務簽證 | 商用ビザ |
| `F` | Family Visit Visa | 探亲签证 | 探親簽證 | 家族訪問ビザ |
| `W` | Work Visa | 工作签证 | 工作簽證 | 就労ビザ |
| `S` | Student Visa | 留学签证 | 留學簽證 | 留学ビザ |
| `R` | Permanent Residence | 永久居留 | 永久居留 | 永住 |

`js/mock/visas.js` 现有 5 条：

| 编号 | 姓名 | 护照号（后四位参与编号） | 类型 |
|---|---|---|---|
| `TASV-V-China-0193-42` | Liorande Vasse | `AU-4820193` | Tourist |
| `TASV-B-USA-0154-78` | Merrek Tolnay | `NV-7730154` | Business |
| `TASV-S-Japan-8721-15` | Ilse Vandermeer | `KL-3308721` | Student |
| `TASV-W-Germany-1208-63` | Orsaline Duquet | `VP-5561208` | Work |
| `TASV-F-France-4470-29` | Halvard Sorenson | `SR-9914470` | Family Visit |

`js/mock/records.js` 中的 `data.visa_number` 与上述编号保持一致。

---

## 8. TODO 契约（后端占位）

| 类别 | 文件 | 注释 |
|---|---|---|
| 原有 4 处 · **已接入**（TOW-LINK-001） | `entry-card.html` | `POST /api/v1/entry-exit`（`type=entry` + `data.fXxx`） |
| 原有 4 处 · **已接入**（TOW-LINK-001） | `update.html` | `POST /api/v1/applications`（`type=update` + `data{}`） |
| 原有 4 处 · **已接入**（TOW-LINK-001） | `apply.html` | `POST /api/v1/applications`（`type=application` + `data{}`） |
| 原有 4 处 · **已接入**（TOW-LINK-001） | `query.html` | `GET /api/v1/records/{tracking_number}` |
| 账户 · **已接入**（TOW-LINK-002） | `register-account.html` | `POST /api/v1/auth/register` |
| 账户 · **已接入**（TOW-LINK-002） | `login.html` | `POST /api/v1/auth/login` |
| 账户 · **已接入**（TOW-LINK-002） | `my.html` | `GET /api/v1/auth/me` |
| 账户 · **已接入**（TOW-LINK-002） | `my.html` | `POST /api/v1/auth/logout` |
| 账户 · **保留待裁定** | `my.html` | `// TODO TCW-001: GET /api/v1/records`（后端无「按用户列申请」端点） |
| 后台 · **已接入**（TOW-LINK-002） | `admin-login.html` | `POST /api/v1/admin/login` |
| 后台 · **已接入**（TOW-LINK-002） | 7 个 `admin-*.html`（非登录页） | `GET /api/v1/admin/me` |
| 后台 · **已接入**（TOW-LINK-002） | 7 个 `admin-*.html`（非登录页） | `POST /api/v1/admin/logout` |
| 后台 · **已接入**（TOW-LINK-002） | 8 个 `admin-*.html` | 写操作 20 处中 18 处已接入；`processes` / `export csv` 待裁定（见 `docs/ADMIN-SKELETON-final.md` §6.1） |

> **统一 fetch 工具**：`frontend/js/api.js` 暴露 `window.APP_API`（`request/get/post/patch/del`），自动带 `Authorization`、5 秒超时、网络失败 `status = 0`；后端地址由 `frontend/js/config.js` 的 `window.APP_CONFIG` 单点管理。账户 3 页 + 官员 8 页 + index 均已挂载。

---

## 9. 红线

1. 大标题四语块不加 `data-i18n`。
2. 页脚保持三行，`VIRTUAL / FICTIONAL` 不得移除。
3. 不得改动原有 4 处 TODO 契约的注释文本。
4. 不得破坏既有 localStorage 结构（允许新增键）。
5. 手写 i18n，禁止第三方库；禁止 npm / 构建步骤。
6. 禁止外链图片资源（图标一律内联 SVG）。
7. 无 emoji。

---

## 10. 后台页面（TOW-ADMIN-001 新增，共 8 页）

| 页面 | 结构要点 |
|---|---|
| `admin-login.html` | 无侧边栏；表单（用户名 / 密码）+ 登录 + 忘记密码（未开放）；本地模拟账号 `admin` / `[removed historical demo credential]` |
| `admin-dashboard.html` | 侧边栏 + 顶栏（欢迎语 + 退出）；4 张 `.admin-stat-card` 全 0；最近操作空态 |
| `admin-queue.html` | 筛选栏（类型 / 日期 / 地区）+ `.admin-table` 表头 + `[data-empty-for]` 空态 |
| `admin-review.html` | `.review-list` 占位（申请人 / 申请信息）+ 暂无附件 + 通过 / 驳回 / 补件（展开 `.admin-note-panel`）/ 返回 |
| `admin-reviews.html` | 筛选栏 + 表头 + 空态 |
| `admin-issue.html` | 编号检索 + 检索前占位 + `.admin-pdf-area` 占位区 + 签发 + 编号格式静态说明 |
| `admin-config.html` | 3 个 `.admin-tab`：免签国（空 + 新增）/ 签证类型（静态 V/B/F/W/S/R）/ 日期设置（两个日期 + 保存） |
| `admin-manage.html` | 6 个 `.admin-tab`：公告 / FAQ / 流程 / 数据库总览（5 项 0 + 导出 CSV）/ 审计日志 / 危险区（`confirm()` 二次确认） |

### 10.1 后台共用结构

- `.admin-layout`（flex）→ `.admin-sidebar`（220px，桌面固定 / 移动端汉堡）+ `.admin-main`
- `.admin-sidebar-menu` 固定 7 项，当前页 `<li class="admin-sidebar-item active">`，每页唯一
- `.admin-topbar`：`#adminUser` 欢迎语 + `#adminTopLogout` 退出
- 写操作按钮统一带 `data-demo-action`，点击弹 `admin.common.demo_msg` toast，不落任何数据
- 7 个非登录页共用 `GUARD_JS`：无 `tianora.admin_session` 即跳转 `admin-login.html`

### 10.2 后台接口占位（`// TODO TCW-ADMIN`）

| 目标接口 | 说明 |
|---|---|
| `POST /api/v1/admin/login` | **已接入**（TOW-LINK-002）：替换 `admin-login.html` 的本地账号比对，token 存 `localStorage["tianora.admin_token"]` |
| `GET /api/v1/admin/me` | **已接入**：替换 7 页的本地会话校验与未登录跳转（失败回落本地会话） |
| `POST /api/v1/admin/logout` | **已接入**：替换 7 页的 `removeItem` 退出（无论成败都清本地） |

其余写操作（通过 / 驳回 / 补件 / 签发 / 配置保存 / 公告 / FAQ / 流程 / 导出 / 清空）待 TCW 阶段按页面逐个登记，明细见 `docs/ADMIN-SKELETON-final.md` §5 / §6。

### 10.3 后台红线补充

8. 后台入口只保留首页页脚一处伪装链接（`footer.link.decoy`），其余页面不得新增后台入口。
9. 后台**已接真实数据**（TOW-LINK-002 解除）：列表 / 统计 / 日志取后端；后端不可达时回落空态与 0，附件仍为「暂无附件」。
10. 不做 PDF 真生成、不做两级权限；演示账号与本地模拟逻辑在后端接入后必须删除。
