# ENGINEERING LOG

> **归档历史快照（非当前操作指南）**：本文保留旧阶段记录，其中流程、文件清单、部署状态和安全描述可能已过时。当前事实以仓库根目录 `README.md` 与 `docs/SECURITY.md` 为准。历史演示口令和个人联系信息已脱敏。

> Tianora FG FRIA 1 Aether · 工程日志
> 承接从 `docs/TASKS-final.md`（施工图）与 `docs/PROJECT_STATE-final.md`（锚点）移出的全部专业内容。
> 三文件分工：`TASKS-final.md` = 做什么 / `PROJECT_STATE-final.md` = 现在怎样 / **本文件 = 为什么这么做、变了什么**。
> 最后更新：2026-10-05（历史快照）。本文件不是当前安全或部署指南；当前行为以代码、根 README 和 `docs/SECURITY.md` 为准。

---

## 1. 版本与编号体系（完整版）

### 1.1 阶段划分

| 阶段 | 编号段 | 性质 | 状态 |
|---|---|---|---|
| Phase A | T-001 ~ TOW-010 | 前端（云端） | ✅ 完成 |
| Phase A.5 | TOW-010-UPPER / -B / FIT-FINAL / DOC-RESET | 前端收尾 + 文档升级 | ✅ 完成 |
| Phase B | TCW-001 起 | 后端（本地） | ✅ **TCW-001 ~ TCW-003 已完成** |
| Phase C | TOW-LINK-00X + 部署 | 部署联调 | 进行中（TOW-LINK-001 / 002 已完成，003 待裁定） |

### 1.2 编号规则表

| 前缀 | 含义 | 使用阶段 |
|---|---|---|
| `T-00X` | 历史（前两项） | Phase A，已完成，不再改动 |
| `TOW-00X` | Tianora / **O**nline / WorkBuddy | Phase A |
| `TOW-010-UPPER(-B)` / `TOW-010-FIT-FINAL` / `TOW-010-DOC-RESET` | 收尾变体（挂在 TOW-010 之后，不另开号段） | Phase A.5 |
| `TOW-UPPER-ULTRA` / `TOW-UPPER-ULTRA-FIX` | 视觉重构 | Phase A.6 |
| `TOW-FINAL` / `TOW-HANDOFF` | 封版 / 交接（一次性，不带序号） | Phase A.7 |
| `TOW-CHANGE-00X` | 内容与 UI 变更 | Phase A → B |
| `TOW-ADMIN-00X` | 官员后台 UI | Phase A → B |
| `TOW-LINK-00X` | 前后端联调（后端先行 TCW，前端跟进 TOW-LINK） | Phase B / C |
| `TCW-00X` | Tianora / **C**omputer / WorkBuddy | Phase B / Phase C |

任务编号大小**不代表完成先后**（例如 `TCW-003` 早于收尾类任务落地属正常），做完即在 `docs/TASKS-final.md` 对应行画 `[x]`。

### 1.2.1 接口计数口径

一个「路径 + 方法」组合计为 **1** 个接口；同一路径的不同查询参数取值（`?status=pending` / `?status=reviewed`）**不重复计数**；同一路径不同方法（`GET` / `POST /admin/config/visa-free`）**分别计数**。

据此全站 **31** 个接口 = 业务 4 + 账户 4 + 官员 23。计数依据为 `backend/app/api/routes*.py` 的 HTTP 装饰器，`docs/API-final.md` §7 分组表须与此一致。

### 1.3 网站版本号规则

`主版本.次版本.补丁 + 代号`，例如 `1.0.0 Aether`。

- 主版本：架构级变更（Vue 3 迁移、后端上线）
- 次版本：新增业务模块（官员后台、入籍开放）
- 补丁：缺陷修正与文案调整
- 代号：每个正式版本一个单词，当前为 `Aether`

版本名 **Tianora FG FRIA 1 Aether**：FG = Federal Government，FRIA = Foreign Resident Identity Administration，1 = 第一版（占位保留），Aether = 版本代号。

---

## 2. 施工图蓝图（完整版）

### 2.1 技术栈全景

| 层 | 选型 | 备注 |
|---|---|---|
| 前端 | HTML + CSS + JS 多页面（非 SPA），无构建、无依赖 | Vue 3 迁移属后续规划 |
| 后端 | Python FastAPI | 未开始（TCW-001） |
| 数据库 | Supabase PostgreSQL | 手动配置 |
| 认证 | Supabase Auth 或 JWT | 用户侧当前无口令 |
| 存储 | Supabase Storage | 照片 / PDF |
| 前端部署 | GitHub Pages | 静态托管 |
| 后端部署 | Hugging Face Spaces（Docker，端口 7860） | |
| PDF 生成 | WeasyPrint + Jinja2 | 模板待定稿 |
| i18n | 手写原生 JS，**禁止引入第三方库** | |

### 2.2 目录结构（完整树形，与磁盘一致）

```
Tianora FRIA Portal/
├── README-final.md                     项目说明 + 免责声明
├── .gitignore                    Python / Node / 环境变量 / IDE / 生成物
├── backend/
│   └── README.md                 后端占位（待 TCW-001 填充）
├── docs/
│   ├── API-final.md                    前后端契约骨架（TOW-010-UPPER 建立）
│   ├── DATABASE-final.md               数据库设计（待 TCW-002）
│   ├── DEPLOY-final.md                 部署方案
│   ├── DISCLAIMER-final.md             中英双语免责声明（权威版本）
│   ├── PRD-final.md                    产品需求文档
│   ├── TASKS-final.md                  施工图（精简清单）
│   ├── PROJECT_STATE-final.md          锚点（一屏可读）
│   └── ENGINEERING-LOG-final.md        本文件（工程日志）
└── frontend/
    ├── index.html                主页面：标题 + 语言切换器 + 公告 + 三大入口 + 入籍附加入口
    ├── register-guide.html       注册指南纯文字占位页
    ├── register.html             身份注册及更新三子模块入口
    ├── entry-card.html           入境卡（四步：签证导入 → 填表 → 确认 → 回执）
    ├── update.html               身份更新（四步：签证核验 → 更新信息 → 确认 → 回执）
    ├── apply.html                身份申请：三类型卡 → 同页表单 → 回执
    ├── query.html                身份查询：输入编号 → 结果 → 未找到（无口令）
    ├── naturalization.html       入籍申请占位页（未开放）
    ├── css/
    │   └── style.css             全站唯一 CSS，按任务分块末尾追加
    ├── js/
    │   ├── i18n.js               四语引擎 + 内联 FALLBACK + replaceYear()
    │   ├── storage.js            本地记录库：APP_STORAGE.save()/getAll()/find()
    │   └── mock/
    │       ├── visas.js          虚构签证演示数据：MOCK_VISAS.find()
    │       └── records.js        虚构身份记录演示数据：MOCK_RECORDS.find()
    └── locales/
        ├── en.json               英文（默认），477 key
        ├── zh-CN.json            简体中文，477 key
        ├── zh-TW.json            繁體中文，477 key
        └── ja.json               日本語，477 key
```

文件行数（当前真值）：`apply.html` 549、`entry-card.html` 515、`update.html` 466、`query.html` 437、`index.html` 105、`register.html` 89、`register-guide.html` 70、`naturalization.html` 77、`style.css` 891、`i18n.js` 968。

### 2.3 数据结构

```
localStorage["tianora.lang"]     = "en" | "zh-CN" | "zh-TW" | "ja"
localStorage["tianora.records"]  = [
  {
    tracking_number: string,   // TIA-{year}-{6} | TIA-ENTRY-{year}-{6} | TIA-UPDATE-{year}-{6}
    type:            "entry" | "update" | "application",
    holder_name:     string,
    submitted_at:    string,   // ISO 8601
    data:            object    // 各页字段，见 API-final.md §3
  }
]

// TOW-CHANGE-002 新增（D-043，后端接入后废弃）
localStorage["tianora.users"]    = [
  { email: string, password: string, registered_at: string }  // 明文，仅演示
]
localStorage["tianora.session"]  = { email: string, login_at: string }
```

- 读取失败静默降级为空数组（`js/storage.js`）。
- 申请进度状态短码：`pending` / `reviewing` / `approved` / `rejected` / `interview`。
- 地区短码：`guangan` / `free-island` / `singapore-sa` / `socialist-union` / `beian` / `nanan` / `special`。
  （TOW-CHANGE-001 起替换；原 `vantara` / `serenis` / `caldris` / `marovia` / `ithoria` / `estmere` 全部废弃，见 CONTENT-REVIEW B-2）

**未来后端 DB 预期表（占位，待 TCW-002）**：`users` / `profiles` / `visa_types` / `applications` / `permits` / `entry_exit_records` / `announcements` / `audit_logs`（源自 PRD 第 10 节初稿）。

### 2.4 接口契约

完整字段映射见 **`docs/API-final.md`**。四处前端占位：

| # | 文件 | 目标接口 |
|---|---|---|
| 1 | `entry-card.html` | `POST /api/v1/entry-exit` |
| 2 | `update.html` | `POST /api/v1/applications`（`type=update`） |
| 3 | `apply.html` | `POST /api/v1/applications`（`type=application`） |
| 4 | `query.html` | `GET /api/v1/records/{tracking_number}` |

### 2.5 i18n 体系

| 项 | 约定 |
|---|---|
| 语言 | 四语：English（默认）、简体中文、繁體中文、日本語；代码 `en` / `zh-CN` / `zh-TW` / `ja` |
| 驱动方式 | `data-i18n="<key>"` 写 `textContent`；页标题用 `<title data-i18n-title="<key>">` |
| **大标题** | `.title-script` / `.title-rule` / `.title-agency` / `.title-sub` 四语常显，**不挂 `data-i18n`**（红线） |
| 数据源 | `locales/<lang>.json`；`fetch` 失败回落 `js/i18n.js` 内联 `FALLBACK`（支持 `file://` 双击打开） |
| 一致性 | 内联 `FALLBACK` 由 json 序列化生成，二者**必须零差异** |
| 持久化 | `localStorage["tianora.lang"]`，切换器 `.lang-switch`，支持 Esc 关闭并交还焦点 |
| 动态 DOM | 页内 `<div class="i18n-source" hidden>` 隐藏源 span + `src(id)` 读取；`query.html`、`entry-card.html`、`update.html` 用 `MutationObserver` 监听源容器，切语后自动重绘 |
| key 命名 | `<页面域>.<类别>.<项>`，跨页复用归入 `common.*` / `region.*` / `validation.*` |
| 第三方库 | **禁止引入** i18next / vue-i18n 等 |

### 2.6 视觉规范

| 项 | 值 |
|---|---|
| 背景 | `#0a1428 → #060d1a` 线性渐变 + 三层金色 radial-gradient 光晕（自上 0.30、自下 0.18、中部柔光 0.06） |
| 主色（金） | `#c9a227` |
| 亮金 | `#e8c968` |
| 描边金 | `rgba(201, 162, 39, 0.3)` |
| 正文色 | `#f0e6d2` |
| 次要文字 | `#b8a882` |
| 大标题字体 | Cinzel Decorative |
| 副标题 / UI 字体 | Cinzel |
| 资源约束 | 不使用任何外部图片，背景全部由 CSS 渐变实现；emoji 图标已在 TOW-UPPER-ULTRA 全部移除 |
| 断点 | 768px（手机）、769–1024px（平板）、1600px+（超大屏容器放宽至 1240px） |
| 页脚 | 全部页面严格一致：免责声明 + 虚拟版权 + 真实版权三行 |

---

## 3. 决策时间线

> 日期说明：Phase A 集中于 2026-10-04 ~ 2026-10-05 完成，早期任务无独立提交记录，日期按文件 mtime 与任务顺序推定，精确到日。

| 编号 | 任务 | 日期 | 决定 | 理由 | 影响文件 |
|---|---|---|---|---|---|
| D-001 | T-001 | 2026-10-04 | 项目定性为纯虚构演示，全站标注 VIRTUAL / FICTIONAL | 杜绝被误认为真实政务系统 | README-final.md、DISCLAIMER-final.md、全部页面页脚 |
| D-002 | T-001 | 2026-10-04 | 四语制，English 为默认 | 面向虚拟国家的外国居民 | locales/*.json、js/i18n.js |
| D-003 | T-002 | 2026-10-05 | 大标题四语常显，不挂 `data-i18n` | 国名需四语同时呈现，不随切换消失 | 全部页面 header |
| D-004 | T-002 | 2026-10-05 | 视觉体系：深蓝底 + 金，禁用外部图片 | 国徽感（seal emblem gold on navy）且零图片依赖 | css/style.css |
| D-005 | TOW-003 | 2026-10-05 | 手写原生 JS i18n，禁第三方库 | 无构建、无依赖的前端约束 | js/i18n.js |
| D-006 | TOW-003 | 2026-10-05 | 语言选择持久化到 `localStorage["tianora.lang"]` | 跨页保持选择 | js/i18n.js |
| D-007 | TOW-004 | 2026-10-05 | 内联 `FALLBACK` 兜底，支持 `file://` 双击打开 | `file://` 下 `fetch` 被阻断 | js/i18n.js |
| D-008 | TOW-006 | 2026-10-05 | 入境记录编号 `TIA-ENTRY-{年}-{6位}` | 与申请编号区分类型 | entry-card.html |
| D-009 | TOW-007 | 2026-10-05 | 更新申请编号 `TIA-UPDATE-{年}-{6位}` | 同上 | update.html |
| D-010 | TOW-008 | 2026-10-05 | 申请编号 `TIA-{年}-{6位}`，提交后立即生成 | PRD 第 7 节明确要求 | apply.html |
| D-011 | TOW-008 | 2026-10-05 | 页脚虚拟版权 + 真实版权双行，`{year}` 动态替换 | 区分虚构主体与真实开发方 | 全部页面页脚、js/i18n.js |
| D-012 | TOW-009 | 2026-10-05 | 查询**无口令**，三类编号本身即凭据 | 演示系统不做认证，编号足够唯一 | query.html |
| D-013 | TOW-009 | 2026-10-05 | 提交记录落 `localStorage["tianora.records"]` | 无后端时仍能演示提交 → 查询闭环 | js/storage.js、三页表单 |
| D-014 | TOW-009 | 2026-10-05 | 13 个同义 key 合并为 `common.*` | 消除跨页重复文案 | locales/*.json、js/i18n.js |
| D-015 | TOW-009 | 2026-10-05 | 表单校验统一在**提交时**触发 | 与既有交互一致，避免输入过程中频繁报错 | 三页表单 |
| D-016 | TOW-009 | 2026-10-05 | 编号客户端生成 + 本地排重，最多重试 10 次 | 后端下发前保证本地不撞号 | 三页表单、js/storage.js |
| D-017 | TOW-009 | 2026-10-05 | 全部页面页脚虚拟版权行中文笔误修正 | 名称出现重复字词 | 全部页面页脚 |
| D-018 | TOW-010 | 2026-10-05 | `common.msg.success_note` **拆回**三页专用 key | 合并后三处业务对象语义不准（入境记录 / 更新申请 / 申请） | locales/*.json、三页表单 |
| D-019 | TOW-010 | 2026-10-05 | 申请页公共字段新增电话格式校验 `/^[0-9+\- ]+$/` | 复用既有 `validation.*`，补齐格式校验 | apply.html |
| D-020 | TOW-010 | 2026-10-05 | 入籍申请**暂未开放**，仅提供占位页与首页入口 | 业务流程未定义 | naturalization.html、index.html |
| D-021 | TOW-010-UPPER | 2026-10-05 | 后端优先，失败 fallback localStorage | 保证离线可演示，后端可用时用权威数据 | docs/API-final.md（待 TCW-001 实施） |
| D-022 | TOW-010-UPPER | 2026-10-05 | mock 数据保留作离线演示，后端为生产源 | `file://` 演示需要可用数据源 | js/mock/visas.js、js/mock/records.js |
| D-023 | TOW-010-UPPER | 2026-10-05 | 联邦制设定，入境卡 / 申请**必含地区字段**，特殊地区做占位 | 联邦制下地区决定受理流程 | 三页表单、locales/*.json |
| D-024 | TOW-010-UPPER | 2026-10-05 | 版本名定为 `Tianora FG FRIA 1 Aether` | 统一对外版本标识 | TASKS-final.md、PROJECT_STATE-final.md |
| D-025 | TOW-010-UPPER | 2026-10-05 | 官员后台等 8 项延后至 Phase B 之后 | 均依赖后端与认证 | TASKS-final.md、本文件 §7 |
| D-026 | TOW-010-UPPER | 2026-10-05 | 表单字段调研参考美国 ESTA/I-94、新加坡 SGAC、中国台湾 TWAC | 对齐真实入境卡字段惯例 | 无代码影响（调研结论） |
| D-027 | TOW-010-UPPER | 2026-10-05 | PDF 方案先 B（官员手动）后 A（自动） | 降低首版实现成本 | PRD 第 8 节、TCW-003 |
| D-028 | TOW-010-UPPER | 2026-10-05 | 部署：GitHub Pages + HF Spaces（7860）+ Supabase | 前端免费静态托管，后端容器托管 | DEPLOY-final.md |
| D-029 | TOW-010-UPPER | 2026-10-05 | 照片上传仅做 UI 占位，实现待后端 | 依赖 Supabase Storage | TASKS-final.md |
| D-030 | TOW-010-UPPER | 2026-10-05 | 后端编号从 `TCW-001` 重新计数，不改 TOW-003~010 | 区分云端 / 本地，保留历史 | TASKS-final.md、本文件 §1.2 |
| D-031 | TOW-FINAL | 2026-10-05 | Phase A 封版 | 前端定稿、预览单文件产出、进入后端阶段 | TASKS-final.md、PROJECT_STATE-final.md、docs/preview/ |
| D-032 | TOW-CHANGE-001 | 2026-10-06 | 签证编号格式 `TASV-{类型号}-{国籍}-{护照后4位}-{2位随机}`，**后端服务端生成**，全局唯一 | 与 TIA 系列有意区分；分隔符由 `/` 改 `-` 避免 URL 解析问题 | docs/API-final.md、PROJECT_STATE-final.md（后端实施待 Phase B） |
| D-033 | TOW-CHANGE-001 | 2026-10-06 | PDF 自动生成：WeasyPrint + Jinja2，A5 单面，底部小字 VIRTUAL / FICTIONAL，嵌二维码跳本网站 | 官员批准后即得正式文件，降低人工成本 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-034 | TOW-CHANGE-001 | 2026-10-06 | PDF 版式：国徽放左上角，无印章，预留官员手写签名栏，加彩色防伪纹理底纹 | 逼真但明确可辨为虚构演示物 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-035 | TOW-CHANGE-001 | 2026-10-06 | 面签：最终目标为 1 对 1 实时通讯，当前只做「预约版」 | 实时通讯依赖后端与通知，先落状态与邮件联系 | PROJECT_STATE-final.md（实时通讯留 Phase D） |
| D-036 | TOW-CHANGE-001 | 2026-10-06 | 用户可以注册（邮箱 + 密码），**不强制**；凭编号即可查询 | 降低使用门槛，登录后可见名下全部申请 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-037 | TOW-CHANGE-001 | 2026-10-06 | 官员独立登录页 + 两级权限（普通官员 / 主管）；只能通过或驳回，不可改用户内容 | 权责分离，避免直接改用户数据 | PROJECT_STATE-final.md（实施待 Phase D） |
| D-038 | TOW-CHANGE-001 | 2026-10-06 | 编号生命周期：申请通过后编号失效（换成签证编号），官员再点「签发」才生成 PDF | 审批与签发分离，留人工确认环节 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-039 | TOW-CHANGE-001 | 2026-10-06 | 驳回后可立刻重申，但生成**新编号** | 保持编号与单次申请一一对应 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-040 | TOW-CHANGE-001 | 2026-10-06 | 超期停留 → 立即离境警告 + 暂时撤销签证 | 明确违规处置口径 | PROJECT_STATE-final.md（实施待 Phase B） |
| D-041 | TOW-CHANGE-002 | 2026-10-06 | 地区下拉改为 **7 项**：`other`（其他地区）为唯一常规可提交项，6 个特殊行政单位统一显示 `region.special_notice` + 占位按钮并**阻止下一步 / 提交**；`region.special` 从下拉移除，key 保留备用 | 原下拉把「特殊地区」当成一个抽象选项，与 B-13-6「6 个新行政单位均属特殊地区」矛盾；改为具体枚举，语义与流程一致 | entry-card.html（`fTravelRegion`）、update.html（`fRegion`）、apply.html（`aRegion`）、locales/*.json、docs/API-final.md §4 |
| D-042 | TOW-CHANGE-002 | 2026-10-06 | 七项内容裁定同步：① FAQ 查询范围改为「申请编号可查、签证 / 永居编号后续版本」；② `portal.service.reference` 语义定为「供查阅」；③ 签证类型码定为 `V`/`B`/`F`/`W`/`S`/`R`；④ 时限文案统一为 `1~3 个工作日` / `1–3 working days`；⑤ 联系邮箱 `[redacted historical contact address]`（演示用途）；⑥ mock 签证号转 TASV 格式（护照后四位 + 两位定数）；⑦ 免签指引改为点击「免签，无签证」按钮 | 清解 TOW-CHANGE-001 遗留的 7 项待裁定，消除文案口径分歧 | locales/*.json（300→337 key）、js/mock/visas.js、js/mock/records.js、docs/API-final.md、docs/UI-SKELETON-final.md |
| D-043 | TOW-CHANGE-002 | 2026-10-06 | 用户账户 **UI 先行，接口留 TODO**：注册 / 登录 / 我的 / 退出全部用 `localStorage["tianora.users"]` / `["tianora.session"]` 本地模拟，UX 与入境卡提交完全一致；**禁止出现「后端服务开发中」字样**；留 4 处 `auth` TODO | 后端未启动但 UI 需可演示；明文 mock 仅用于演示，密码哈希待后端 | 新建 register-account.html / login.html / my.html；css/style.css；locales/*.json；docs/API-final.md §2.1、docs/UI-SKELETON-final.md |

---

## 4. 变更日志

| 任务 | 改动文件 | 行数 | 影响面 |
|---|---|---|---|
| T-001 | 新建 README-final.md、.gitignore、docs/ 骨架、backend/README.md | — | 仓库初始化、免责声明权威版 |
| T-002 | 新建 index.html、css/style.css | — | 首页骨架与视觉基调 |
| TOW-003 | 新建 locales/*.json、js/i18n.js；改 index.html | — | 全站四语能力 |
| TOW-004 | 新建 register-guide.html；改 style.css（标题方案 B、光晕） | — | 占位页 + `file://` 兜底 |
| TOW-005 | 新建 register.html | 89 | 三子模块入口 |
| TOW-006 | 新建 entry-card.html、js/mock/visas.js | 515 / 70 | 入境卡四步 + 虚构签证数据 |
| TOW-007 | 新建 update.html | 466 | 身份更新四步 |
| TOW-008 | 新建 apply.html；改 6 页页脚 | 549 | 三栏申请 + 全站版权并入 |
| TOW-009 | 新建 query.html（437）、js/storage.js（65）、js/mock/records.js（125） | — | 查询闭环 + 六类清账 |
| TOW-010 | 新建 naturalization.html（77）；改 index.html、apply.html、entry-card.html、update.html、style.css、locales/*.json、js/i18n.js | — | 入籍占位 + 回执文案拆分 + 电话校验 |
| TOW-010-UPPER | 改 entry-card.html、update.html、apply.html、style.css、locales/*.json、js/i18n.js；**新建 docs/API-final.md** | json 191→206 key | 地区字段（3 页）、契约骨架、无障碍 / 响应式增强 |
| TOW-010-UPPER-B | 改 docs/TASKS-final.md、docs/PROJECT_STATE-final.md | — | 双文档升级为施工图 + 日志 |
| TOW-010-FIT-FINAL | 改 apply.html、update.html、entry-card.html；改 README-final.md、docs/DATABASE-final.md、backend/README.md | — | 三处缺陷修补 + 三处过时编号更新 |
| TOW-010-DOC-RESET | 精简 docs/TASKS-final.md、docs/PROJECT_STATE-final.md；**新建 docs/ENGINEERING-LOG-final.md** | — | 专业内容迁移，三个文件分工明确 |
| TOW-FINAL | 新建 docs/preview/（3 份单文件预览）；改 TASKS-final.md、PROJECT_STATE-final.md、ENGINEERING-LOG-final.md | — | Phase A 封版 |
| TOW-HANDOFF | 新建 docs/HANDOFF-final.md、docs/FILE-TREE-final.txt | 264 / 50 | 交接说明与目录树 |
| TOW-CHANGE-001 | 改 locales/*.json（299→300 key）、index.html、update.html、entry-card.html、apply.html、css/style.css、js/i18n.js；改 docs/API-final.md、PROJECT_STATE-final.md、TASKS-final.md、ENGINEERING-LOG-final.md、HANDOFF-final.md、FILE-TREE-final.txt；新建 docs/CONTENT-REVIEW-final.md、docs/CONTENT-REVIEW-EXECUTED-final.md；重打两个 zip；预览仅保留 index-preview.html | style.css 1617→1656 | 内容替换（B-1~B-10）+ 地区枚举换 6 个新行政单位 + 删除「信息变更」+ 首页顶部版本公告 |
| TOW-CHANGE-002 | 新建 frontend/register-account.html（256）、login.html（244）、my.html（261）；改 entry-card.html、update.html、apply.html（地区下拉 7 项 + 特殊阻止）、index.html（顶部账户入口）、11 页页脚（+3 账户链接）、css/style.css、js/mock/visas.js、js/mock/records.js；改 locales/*.json（300→337 key）、js/i18n.js；改 docs/API-final.md、PROJECT_STATE-final.md、TASKS-final.md、ENGINEERING-LOG-final.md、HANDOFF-final.md、FILE-TREE-final.txt、CONTENT-REVIEW-final.md；**新建 docs/UI-SKELETON-final.md**；重打两个 zip；重生成 index-preview.html | style.css 1656→1813 | 用户账户 UI（本地模拟，D-043）+ 地区下拉修正（D-041）+ 七项裁定同步（D-042） |
| TCW-001 | 新建 `backend/`（app/main.py、config.py、database.py、models/、services/、api/routes.py）、requirements.txt、Dockerfile、.env.example | 骨架 4 接口：`GET /health`、`POST /entry-exit`、`POST /applications`、`GET /records/{编号}` | 服务端编号下发（查库排重、最多 10 次）；统一 `{error:{code,message}}` 错误体 |
| TCW-002 | 新建 `backend/app/models/tables.py`（8 表）、`app/services/store.py`、`app/services/numbering.py` | 表 0 → **8** | SQLite 落库；`TIA-{年}-{6位}` 编号体系 |
| TCW-003 | 新建 backend/app/services/security.py、app/api/deps.py、app/api/routes_auth.py、app/api/routes_admin.py；改 app/config.py（+4 项鉴权配置）、app/models/tables.py（+4 表 + 2 字段）、app/models/schemas.py（+22 个 Pydantic 模型）、app/services/store.py（`write_audit` 加 actor）、app/services/numbering.py（`permit` → `TAP`）、app/main.py（注册 3 个 router）、.env.example、README-final.md | 接口 4 → **31**；表 8 → **12** | 账户 4 + 官员 23 个接口落地（D-051 / D-052），功能测试 55/55 |
| TOW-LINK-002 | 新建 frontend/js/api.js（131 行）；改 register-account.html、login.html、my.html + 8 个 admin 页（挂载 config.js / api.js 并接入 fetch）；改 locales/*.json（470→477 key）、js/i18n.js；改 docs/ 全部锚点 | 四语 470 → **477** key | 账户 3 页 + 官员 8 页接入（D-053），双场景端到端 29/29 |

---

## 5. 审查记录

| 任务 | 审查结论 |
|---|---|
| T-001 | 10 个文件按原文落地；无变量未定义、无引用缺失；`.gitignore` 经临时仓库实测生效；无需修正 |
| T-002 | 3 个文件落地；HTML 标签闭合、CSS 变量零未定义、768px 断点已覆盖；无需修正 |
| TOW-003 | 四份 json 各 13 key 完全一致；11 个 `data-i18n` 全覆盖；真实浏览器冒烟通过；无需修正。遗留：`file://` 下 fetch 失败 |
| TOW-004 | 标题改方案 B；光晕加强；新增内联 FALLBACK 修复 `file://`；register-guide 落地；json 17 key；无需修正。遗留：`file://` 下浏览器仍打印协议错误（不可消除，功能已兜底） |
| TOW-005 | register.html 落地；json 26 key；三卡 href 正确；FALLBACK 零差异；双场景冒烟一致、零 pageerror；无需修正。遗留：`.entry-grid` 与标题间距不足（TOW-006 已补 CSS） |
| TOW-006 | 通过。遗留：①表单/步骤 CSS 超出 D 项范围（约 20 条）②未做表单非空校验 ③入境记录不落库，刷新即失 |
| TOW-006 遗留处置（TOW-009 补录） | ①CSS 超范围 —— **保留**（TOW-007 归入正式样式）②表单校验 —— **已修复** ③不落库 —— **已修复** |
| TOW-007 | 通过。遗留：①CSS 末尾追加 7 条新规则 ②修复 `[hidden]` 被 `display: flex` 覆盖的层叠缺陷 ③未做表单校验 ④更新申请不落库 ⑤存在同义 key 可合并 |
| TOW-007 遗留处置（TOW-009 补录） | ①CSS 追加 —— **保留** ②`[hidden]` 兜底 —— **保留，重要** ③表单校验 —— **已修复** ④不落库 —— **已修复** ⑤同义 key —— **已合并** |
| TOW-008 | 通过。apply.html 三类型同页表单落地；编号 `TIA-{年}-{6位}`；版权双行并入 6 页页脚；json 89 → 143 key |
| TOW-008 遗留处置（TOW-009 补录） | ①受理编号随机数 —— **已加唯一性检查**（最多重试 10 次）；服务端下发留待 TCW-001 ②6 页版权笔误 —— **已修复** ③报告文字损坏 —— **仅报告层问题，非交付缺陷** |
| TOW-009 | 通过。query.html 三段式落地；双数据源；json 143 → 183 key；13 个同义 key 合并；三页表单校验；编号唯一性；笔误修复 |
| TOW-009 遗留处置（TOW-010 补录） | ①`common.msg.success_note` 过度合并 —— **已修复**（拆回三专用 key）②`js/storage.js` 曾误删 `getAll()` —— **已修复** |
| TOW-010 | 通过。naturalization.html 占位页落地；首页 `.extra-link` 入口；`success_note` 拆回三页专用 key；申请页电话校验；json 183 → 191 key；双协议 8 页冒烟零错误 |
| TOW-010-UPPER | 通过。三页地区字段落地，json 191 → 206 key；`docs/API-final.md` 契约骨架建立；无障碍增强（报错 `role="alert"` + `aria-invalid` + `aria-describedby`、语言菜单 Esc 关闭并交还焦点）；响应式补 1024 / 1600 断点；语义缺陷修正一处（入境卡第一步返回键文案）；前端善后审计全部通过 |
| TOW-010-UPPER-B | 通过（文档元任务）。TASKS-final.md 重构为 0–6 节施工图；PROJECT_STATE-final.md 重构为 0–5 节日志；决策时间线回填 30 条 |
| TOW-010-FIT-FINAL | 通过。三处缺陷（`aRegion` / `fRegion` 报错残留、特殊地区可绕过提交）已修且回归验证不复现；README / DATABASE / backend-README 三处过时编号更新，全仓 `T-011` / `T-012` 零残留 |

---

## 6. 阶段总览与编号规则总表

| 阶段 | 编号段 | 性质 | 状态 |
|---|---|---|---|
| Phase A | T-001 ~ TOW-010 | 前端（云端，只写不跑） | ✅ 完成 |
| Phase A.5 | TOW-010-UPPER / -B / FIT-FINAL / DOC-RESET | 前端收尾 + 文档升级 | ✅ 完成 |
| Phase B | TCW-001 起 | 后端（本地） | ✅ **TCW-001 ~ TCW-003 已完成**（骨架 / 8 表 / +27 接口 = 31） |
| Phase C | TOW-LINK-00X + 部署 | 部署联调 | 进行中（TOW-LINK-001 / 002 已完成，003 待裁定） |

| 前缀 | 含义 | 使用阶段 |
|---|---|---|
| `T-00X` | 历史（前两项） | Phase A（已完成，不再改动） |
| `TOW-00X` | Tianora / **O**nline / WorkBuddy | Phase A |
| `TOW-010-*` | 收尾变体（挂在 TOW-010 之后，不另开号段） | Phase A.5 |
| `TOW-UPPER-*` | 视觉重构 | Phase A.6 |
| `TOW-FINAL` / `TOW-HANDOFF` | 封版 / 交接（一次性） | Phase A.7 |
| `TOW-CHANGE-00X` | 内容与 UI 变更 | Phase A → B |
| `TOW-ADMIN-00X` | 官员后台 UI | Phase A → B |
| `TOW-LINK-00X` | 前后端联调 | Phase B / C |
| `TCW-00X` | Tianora / **C**omputer / WorkBuddy | Phase B / Phase C |

同步至 `docs/TASKS-final.md` §编号规则（同表，权威版在其中）。

### Phase C 规划（部署）

| 项 | 说明 |
|---|---|
| GitHub Pages 前端部署 | 静态多页面，无构建步骤 |
| Hugging Face Spaces 后端部署 | Docker，端口 7860 |
| Supabase 数据库配置 | 手动配置，密钥不入库 |
| 前后端联调 | 替换 4 处 `// TODO TCW-001` 占位 |
| 版本冻结 | 冻结 `Tianora FG FRIA 1 Aether` |

---

## 7. 阶段二后规划（完整版）

以下项目**存在但未排期**，依赖与优先级已登记，待 Phase B 之后评估。

| 项 | 依赖 | 优先级 |
|---|---|---|
| ~~官员后台（审核 / 驳回 / 补件）~~ | 后端 + 认证 | 高（前端 UI 骨架已于 TOW-ADMIN-001 完成，剩余为后端接口） |
| ~~管理员后台（角色 / 审计）~~ | 后端 + 认证 | 中（前端 UI 骨架已于 TOW-ADMIN-001 完成，剩余为后端接口） |
| 用户注册登录体系 | 后端 + Auth | 高 |
| 公告发布后台 | 后端 | 低 |
| 面签预约流程 | 后端 + 通知 | 中 |
| 照片上传功能 | 后端 + 存储 | 中 |
| 特殊地区跳转（外部链接） | 后端或纯前端 | 低 |
| 入籍申请正式开放 | 业务决策 | 待定 |
| 去玩具化视觉重构（TOW-UPPER-ULTRA） | 纯前端 | 中 |

---

## 8. TOW-ADMIN-001 决策补充（D-044 ~ D-048）

| 编号 | 决策 | 落点 |
|---|---|---|
| D-044 | 后台 8 页骨架先行：无数据、无后端；共用一套侧边栏（桌面 220px 固定 + 移动端汉堡），7 项菜单每页唯一 `.active`；样式以 `TOW-ADMIN-001` 块追加，纯原生无第三方 UI 库 | 8 个 `admin-*.html`；`css/style.css`（1813 → 2211 行） |
| D-045 | 官员登录本地模拟：演示账号 `admin` / `[removed historical demo credential]`，会话写 `localStorage["tianora.admin_session"]`；7 个非登录页无会话即 `location.replace` 到登录页；**后端接入后必须删除** | `admin-login.html`；7 页 `GUARD_JS` |
| D-046 | 后台入口仅首页一处伪装链接：页脚 Information 栏末行 `footer.link.decoy`，次要文字色、无下划线、悬停不变金；其余 13 页不暴露 | `index.html`；`.footer-link-decoy` |
| D-047 | 全部写操作按钮统一 toast「后端服务未接入，操作已记录（演示）」；PDF 只做占位区不做真生成；签发页静态标注编号格式 `TASV-{类型}-{国籍}-{护照后4位}-{2位随机}` | 8 页 `[data-demo-action]`；`admin-issue.html` |
| D-048 | 两级权限（普通官员 / 主管）本轮**不做**，只做一级；后台接口占位独立编号 `// TODO TCW-ADMIN`，不混入既有 4 处 `// TODO TCW-001` | 8 页；`docs/ADMIN-SKELETON-final.md` §6 |
| D-050 | 前端联调策略（TOW-LINK-001）：提交 / 查询一律直接请求后端；失败不保存个人字段、不生成受理编号；API origin 由代码配置，不接受 URL 参数或浏览器存储覆盖；不改动视觉与结构；账户 5 处 TODO 留 TOW-LINK-002 | `js/config.js`；entry-card / update / apply / query 四页 |
| D-049 | 后台写操作注释补齐（TOW-ADMIN-002）：8 个 admin 页全部写操作按钮在其 JS 处理函数内补齐 `// TODO TCW-ADMIN: <端点>`，共 20 处写操作 + 14 处会话 = 34 处；同步新建 `docs/MANIFEST-final.md`（12 节产出物清单） | 8 个 `admin-*.html`；`docs/MANIFEST-final.md` |
| D-051 | 账户接口方案（TCW-003）：注册重复邮箱 **409**、登录校验失败 **401**；token 用 HS256 JWT **纯标准库**实现（`hmac` + `hashlib` + `base64.urlsafe_b64encode`，不引 PyJWT），密钥走 `.env` 的 `AUTH_SECRET`，有效期 `AUTH_TOKEN_TTL_MINUTES`（默认 720 分钟）；口令 PBKDF2-HMAC-SHA256 + 16 字节随机盐 + 120000 轮，格式 `pbkdf2_sha256$<rounds>$<salt>$<digest>`；登出把 `jti` 写 `config` 表 `blacklist:{jti}` 实现服务端失效 | `app/services/security.py`（新建）；`app/api/routes_auth.py`（新建）；`app/config.py` |
| D-052 | 官员接口与鉴权方案（TCW-003）：用户 token 与官员 token **分开签发**（`role: "user"` / `"admin"`），`/admin/*` 统一走 `current_admin` 依赖并查 `admin_sessions` 未 revoked，用户 token 访问 admin 一律 **401**；本轮只做一级权限，全部放行，两级权限留扩展位；官员全部写操作落 `audit_logs`，actor 记 `admin:<username>`；签发走 `TAP-{年}-{6位}` 编号，PDF 端点固定 **501** 占位 | `app/api/deps.py`（新建）；`app/api/routes_admin.py`（新建）；`app/models/tables.py` |
| D-053 | 前端统一 fetch 工具（TOW-LINK-002）：新建 `frontend/js/api.js` 暴露 `window.APP_API`，`request(method, path, body, auth)` 中 auth 取 `false` / `true`（用户）/ `'admin'`（官员）；5 秒超时用原生 `AbortController` + `Promise.race`；**网络层失败统一 `status = 0`**（`fetch` 原生 reject 无 status，必须归一，否则 `isOffline` 判不出回落）；有响应体的后端业务错误**不回落**，直接显示后端文案 | `js/api.js`（新建）；账户 3 页 + 官员 8 页 |
| D-053 | 前端统一 fetch 工具（TOW-LINK-002）：新建 `frontend/js/api.js` 暴露 `window.APP_API`，`request(method, path, body, auth)` 中 auth 取 `false` / `true`（用户）/ `'admin'`（官员）；5 秒超时用原生 `AbortController` + `Promise.race`；**网络层失败统一 `status = 0`**（`fetch` 原生 reject 无 status，必须归一，否则 `isOffline` 判不出回落）；有响应体的后端业务错误**不回落**，直接显示后端文案 | `js/api.js`（新建）；账户 3 页 + 官员 8 页 |
| **D-054** | **锚点文件全量审核（本轮）**：建立机器化审计脚本，以「磁盘事实」为唯一基准逐个核对 19 份锚点文档；**接口计数口径定为「一个路径 + 方法计 1 个，同路径不同查询参数不重复计数」**；据此修正官员 24 → **23**（`GET /admin/applications` 的 `?status` 两种取值原被当成两个接口）、全站 32 → **31**、TCW-003 新增 28 → **27** | `docs/API-final.md` §7 / §9.2、`ENGINEERING-LOG-final.md`、`FILE-TREE-final.txt`、`HANDOFF-final.md`、`MANIFEST-final.md`、`PROJECT_STATE-final.md`、`TASKS-final.md`、`README-final.md`、`UI-SKELETON-final.md`、`ADMIN-SKELETON-final.md` |
| **D-055** | **锚点文档统一加 `-final` 后缀（2026-10-14）**：19 份锚点文档（`docs/` 下 17 份 md + 1 份 FILE-TREE 目录树 + 仓根 README）统一重命名为 `<原名>-final.<ext>`；全部交叉引用（文档内 323 处 + 28 个自检脚本约 350 处）同步更新；`backend/README.md` 按规则**不加后缀** | 19 份锚点文档；28 个自检脚本 |

### 10.6 锚点文档重命名（D-055）

| 项 | 说明 |
|---|---|
| 命名格式 | `<原名>-final.<ext>`，如 `PROJECT_STATE.md` → `PROJECT_STATE-final.md` |
| 范围 | 19 份：锚点 3 / 契约 1 / 图纸 4 / 清单 3 / 产出 3 / 实录 5 |
| 引用同步 | 文档内交叉引用 323 处 + 自检脚本 350 处，全部改为新名 |
| **例外** | `backend/README.md` **不加后缀**（属后端产物，非锚点文档） |
| 验证 | 无旧名残留；9 个自检脚本全绿；6 个 zip 重打 |

> **踩坑记录**：`FILE-TREE-final.txt` 与 `HANDOFF-final.md` 的目录树用**缩进**表达层级，
> `backend/README.md` 在其中只写作 `└── README.md`（无 `backend/` 前缀），
> 基于字面量 `backend/README.md` 的保护规则覆盖不到，曾误改为 `README-final.md`。
> 已按行号精确还原 11 处（`FILE-TREE` 1、`HANDOFF` 1、`ENGINEERING-LOG` 1、
> `PROJECT_STATE` 1、`MANIFEST` 1、`CLOUD-STUDIO-LOG` 5，另 1 处为云端占位项目说明）。
> 结论：**目录树类文件做批量改名时，必须先按缩进解析出真实路径再替换，不能只做字面量替换。**


**D-054 修正明细**（均为「文档声称值 vs 磁盘实际值」不一致，非代码缺陷）：

| 项 | 原声称 | 实际 | 处理 |
|---|---|---|---|
| 官员接口数 | 24 | **23** | `API-final.md` §9.2 合并重复行并重编号 1~23；7 份文档同步 |
| 全站接口数 | 32 | **31** | 同口径修正，共 8 处声称点 |
| TCW-003 新增数 | 28 | **27** | 账户 4 + 官员 23 |
| 官员「列表 / 详情」分组 | 3 | **2** | 分组表与 §10.1 同步 |
| 四语 key（当前状态声称） | 337 / 206 | **477** | `UI-SKELETON-final.md`、`HANDOFF-final.md` 2 处、`ENGINEERING-LOG-final.md` §2.2 目录树 4 处 |
| 决策索引上限 | D-049 | **D-053**（本轮追加 D-054） | `MANIFEST-final.md` |
| `css/style.css` 行数 | 1813 | **2211** | `UI-SKELETON-final.md` |
| `js/api.js` 行数 | 127 | **131** | `ENGINEERING-LOG-final.md` 2 处 |
| `UI-SKELETON-final.md` 静态资源 | 缺 `config.js` / `api.js`；`i18n.js` 1492 行 | 补全 + **2052** 行 | 改为表格并按磁盘取值 |
| 根 `README-final.md` | 停在 Phase A，TCW 未勾选、`本地运行` 待补充 | Phase B 完成 / Phase C 进行中 | 全量重写 |
| 编号规则 | 3 条 | **9 类前缀** | `TASKS-final.md`（权威版）+ `PROJECT_STATE-final.md` + `ENGINEERING-LOG-final.md` §1.2 / §6 |

**未改动项（经核对属合法历史，不是错误）**：变更日志与「阶段性实录」中的旧 key 数（206 / 300 / 337 / 468 / 470）、TCW-002 的「8 张表」、TOW-LINK-001 的「账户 5 处 TODO 未动」等均描述当时状态，保留原样。

### 变更量

| 项 | 变化 |
|---|---|
| 前端页面 | 14 → **22** 页（新增 8 个 `admin-*.html`） |
| 四语文案 | 337 → **468** key（+131） |
| 样式 | `css/style.css` 1813 → **2211** 行（`TOW-ADMIN-001` 块，仅追加） |
| 新增文档 | `docs/ADMIN-SKELETON-final.md` |
| 验证 | 22 页双协议（HTTP + `file://`）冒烟全通过；HTTP 49 项 / `file://` 34 项 0 失败 |

### TOW-ADMIN-002 变更量

| 项 | 变化 |
|---|---|
| 8 个 admin 页 | 仅增注释行，去注释后 md5 与 ADMIN-001 完全一致（零逻辑改动，已实证） |
| `// TODO TCW-ADMIN` | 14 → **34** 处（新增写操作 20 处） |
| 新增文档 | `docs/MANIFEST-final.md`（132 行，12 节） |
| 两个 zip | 重打并覆盖（见 ADMIN-002 报告 §4） |

---

## 9. TOW-LINK-001 前端联调（D-050）

### 决策要点

| 项 | 内容 |
|---|---|
| 地址管理 | `frontend/js/config.js` 暴露 `window.APP_CONFIG`；API origin 固定为代码配置，不接受用户可控覆盖 |
| API origin | 当前由 `frontend/js/config.js` 代码配置；不接受 URL 参数或 localStorage 覆盖 |
| 超时 | 5000ms，用 `AbortController` + `Promise.race` 原生实现，不引第三方库 |
| 请求体 | 按 `docs/API-final.md` §3：`type` + `data{}`；`entry` 的 `data` 沿用控件 id（`fXxx`），另附扁平镜像键兼容手工 curl |
| 成功路径 | 用后端下发编号覆盖回执 → 写 localStorage → 隐藏离线提示 |
| 失败路径 | 网络错误 / 4xx / 5xx / 5 秒超时 → 沿用前端生成编号 → 写 localStorage → 显示 `common.msg.offline_fallback` + `_hint` |
| 查询页 | 先 `GET /api/v1/records/{编号}`，失败回落 `APP_STORAGE.find()` → `MOCK_RECORDS.find()` |
| 不做的 | 视觉与结构零改动；不新增页面；账户 5 处 `// TODO TCW-001` 未动（TOW-LINK-002） |

### 变更量

| 项 | 变化 |
|---|---|
| 新增文件 | `frontend/js/config.js`（66 行，原生 JS） |
| 改动页面 | `entry-card.html` / `update.html` / `apply.html` / `query.html`（各注入 `apiRequest` / `saveLocal` / `showOfflineNote` + 改写提交 / 查询）+ `index.html`（挂载 `config.js`） |
| 四语文案 | 468 → **470** key（新增 `common.msg.offline_fallback`、`common.msg.offline_fallback_hint`） |
| TODO | 业务 4 处 `// TODO TCW-001` 已替换为真实 fetch；账户 5 处保留 |
| 验证 | 本地 uvicorn + Chromium 双路径实跑 18/18 通过；22 页双协议冒烟通过 |

---

## 10. TCW-003 + TOW-LINK-002（D-051 ~ D-053）

### 10.1 后端 TCW-003 · 27 个接口（D-051 / D-052）

| 组 | 数量 | 端点 |
|---|---|---|
| 账户 | 4 | `POST /auth/register`（重复 409）、`POST /auth/login`（失败 401）、`GET /auth/me`、`POST /auth/logout`（jti 黑名单） |
| 官员会话 | 3 | `POST /admin/login`、`GET /admin/me`、`POST /admin/logout`（`admin_sessions.revoked`） |
| 列表 / 详情 | 2 | `GET /admin/applications?status=…`（`status` 取 `pending` / `reviewed` / `all`）、`GET /admin/applications/{tracking_number}`（不存在 404；也接受数字 id）。同一端点的 `status` 取值不重复计数 |
| 审核动作 | 3 | `POST /admin/applications/{id}/approve`、`/reject`、`/request-info`（状态分别落 `approved` / `rejected` / `info_requested`） |
| 签发 | 2 | `POST /admin/issue/{tracking_number}`（发 `TAP-{年}-{6位}`）、`GET /admin/issue/{tracking_number}/pdf`（固定 **501**） |
| 配置 | 7 | `GET/POST /admin/config/visa-free`、`DELETE /admin/config/visa-free/{code}`、`GET/POST /admin/config/visa-types`、`DELETE /admin/config/visa-types/{code}`、`PATCH /admin/config/dates` |
| 管理 | 6 | `GET/POST /admin/announcements`、`GET/POST /admin/faqs`、`GET /admin/logs`、`POST /admin/danger/clear` |

| 项 | 实现 |
|---|---|
| JWT | HS256，**纯标准库**（`hmac` + `hashlib` + `base64.urlsafe_b64encode`），payload 含 `sub` / `role` / `jti` / `iat` / `exp` |
| 口令 | PBKDF2-HMAC-SHA256，16 字节随机盐，120000 轮 |
| 角色 | `role: "user"` 与 `role: "admin"` 分开签发与校验；用户 token 访问 `/admin/*` 一律 401 |
| 失效 | 用户登出写 `config` 表 `blacklist:{jti}`；官员登出置 `admin_sessions.revoked = True` |
| 审计 | 官员写操作全量落 `audit_logs`，actor 形如 `admin:<username>` |
| 库表 | 8 → **12**：新增 `admin_sessions` / `visa_free_countries` / `config` / `faqs`；`users` 补 `full_name`；`applications` 补 `reviewed_at` |

### 10.2 前端 TOW-LINK-002 · 11 页接入（D-053）

| 组 | 页面 | 接入点 |
|---|---|---|
| 账户 3 页 | `register-account.html` | `POST /auth/register`；成功跳 login；失败显示后端文案；网络失败回落 localStorage |
| | `login.html` | `POST /auth/login`；成功 `APP_API.setUserToken` 跳 my；失败显示「邮箱或密码错误」 |
| | `my.html` | `GET /auth/me`（带 token）；失败跳 login；退出 `POST /auth/logout` |
| 官员 8 | `admin-login.html` | `POST /admin/login`，成功 `APP_API.setAdminToken` |
| | `admin-dashboard.html` | `GET /admin/me` 回填用户名；`POST /admin/logout` |
| | `admin-queue.html` | `GET /admin/applications?status=pending` 渲染 `queueBody` |
| | `admin-review.html` | `GET /admin/applications/{id}` 回填 9 项；approve / reject / request-info |
| | `admin-reviews.html` | `GET /admin/applications?status=reviewed` 渲染 `reviewsBody` |
| | `admin-issue.html` | `GET /admin/applications/{tracking}` 检索 + `POST /admin/issue/{tracking}` |
| | `admin-config.html` | 免签国 3 端点 + 签证类型 3 端点 + `PATCH /admin/config/dates` |
| | `admin-manage.html` | 公告 2 + FAQ 2 + `GET /admin/logs` + `POST /admin/danger/clear` |

### 10.3 变更量

| 项 | 变化 |
|---|---|
| 新增文件（后端） | `app/services/security.py`、`app/api/deps.py`、`app/api/routes_auth.py`、`app/api/routes_admin.py` |
| 新增文件（前端） | `frontend/js/api.js`（131 行，原生 JS） |
| 接口 | 4 → **31**（业务 4 + 账户 4 + 官员 23） |
| 库表 | 8 → **12** |
| 四语文案 | 470 → **477** key（新增 `adminqueue.btn.view`、`adminconfig.btn.delete`、`adminconfig.prompt.code`、`adminconfig.prompt.type`、`adminconfig.msg.saved`、`adminmanage.prompt.announcement_title`、`adminmanage.prompt.faq_question`、`adminmanage.msg.cleared`） |
| TODO | 官员 34 处 `// TODO TCW-ADMIN` **全部清除**；账户 4 处 `// TODO TCW-001` 已清除，`my.html` 保留 1 处 `GET /api/v1/records`（后端无对应端点，待裁定） |
| 验证 | 后端接口功能测试 **55/55**；前端双场景（可达 / 不可达）端到端 **29/29**；22 页双协议冒烟 **44/44** |

### 10.5 交付包统一重打（2026-10-07 21:31）

6 个 zip 全部重打并做「新鲜度校验」（完整性：磁盘应入包文件零遗漏；一致性：包内条目与磁盘 md5 逐字节相同），由 `s53_pack_all.py` 自动执行。

| 包 | 条目 | 字节 | 定位 |
|---|---|---|---|
| `backend-full-v2.zip` | 21 | 27,855 | 当前后端交付版 |
| `frontend-deploy-v2.zip` | 33 | 182,977 | 当前前端交付版 |
| `Tianora-FRIA-Portal-1-Aether.zip` | 89（75 文件 + 14 目录） | 378,145 | 版本总括存档 |
| `docs-anchors-v2.zip` | 19 | 109,615 | 锚点文档交付 |
| `backend-full.zip` | 21 | 27,855 | 早期同名包，已刷新 |
| `frontend-deploy.zip` | 33 | 182,977 | 早期同名包，已刷新 |

> 重打前 `Tianora-FRIA-Portal-1-Aether.zip` 与 `frontend-deploy.zip` 停留在 14:45，晚于该时刻有 45 个文件改动（TCW-003 后端 + TOW-LINK-002 前端 + 锚点审核），属实过期，本轮已修正。

### 10.4 端口对照（内部沙盒 vs 外部）

| 环境 | 端口 | 说明 |
|---|---|---|
| 内部沙盒 uvicorn（联调用） | **8011** | 仅本地回环，不对外 |
| 内部沙盒静态服务（冒烟用） | **8099** / **8799** | 仅本地回环 |
| 腾讯云 Cloud Studio | **8000** | 对外映射端口，`config.js` 默认地址即其公网域名 |
| Docker / Hugging Face Spaces | **7860** | `backend/Dockerfile` 监听端口 |
